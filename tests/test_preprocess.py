from pathlib import Path

import joblib
import pandas as pd
import pytest
from sklearn.preprocessing import StandardScaler

from ml.preprocess import (
    SCALED_COLUMNS,
    remove_duplicates,
    save_outputs,
    scale_features,
    split_data,
    split_features_target,
)


def test_remove_duplicates_keeps_first_row_and_preserves_input() -> None:
    data = pd.DataFrame({"Time": [10, 10, 10], "Amount": [20, 20, 20], "Class": [0, 1, 0]})
    original = data.copy()

    pd.testing.assert_frame_equal(remove_duplicates(data), original.head(2))
    pd.testing.assert_frame_equal(data, original)


def test_split_features_target_keeps_all_feature_columns_and_labels() -> None:
    data = pd.DataFrame({"Time": [10, 20], "V1": [0.1, 0.2], "Amount": [5, 15], "Class": [0, 1]})

    features, target = split_features_target(data)

    pd.testing.assert_frame_equal(features, data[["Time", "V1", "Amount"]])
    pd.testing.assert_series_equal(target, data["Class"])


def test_split_data_is_stratified_disjoint_and_reproducible() -> None:
    features = pd.DataFrame({"Time": range(100)})
    target = pd.Series([0] * 80 + [1] * 20, name="Class")

    splits = split_data(features, target)
    repeated = split_data(features, target)

    assert [len(labels) for _, labels in splits] == [70, 15, 15]
    assert [int(labels.sum()) for _, labels in splits] == [14, 3, 3]
    rows = []
    for (split_features, labels), (repeat_features, repeat_labels) in zip(splits, repeated):
        assert split_features.index.equals(labels.index)
        pd.testing.assert_series_equal(labels, target.loc[split_features.index])
        pd.testing.assert_frame_equal(split_features, repeat_features)
        pd.testing.assert_series_equal(labels, repeat_labels)
        rows.extend(split_features.index)

    assert sorted(rows) == list(features.index)


def test_split_data_requires_both_classes() -> None:
    features = pd.DataFrame({"Time": range(10)})
    target = pd.Series([0] * 10, name="Class")

    with pytest.raises(ValueError, match="requires both normal and fraudulent transactions"):
        split_data(features, target)


def test_scale_features_uses_training_scaler_and_preserves_other_columns() -> None:
    train = pd.DataFrame({"Time": [0, 10], "V1": [0.1, 0.2], "Amount": [10, 30]})
    validation = pd.DataFrame({"Time": [20, 30], "V1": [0.3, 0.4], "Amount": [50, 70]})
    original_train = train.copy()
    original_validation = validation.copy()
    scaler = StandardScaler().fit(train[SCALED_COLUMNS])

    scaled_train = scale_features(train, scaler)
    scaled_validation = scale_features(validation, scaler)

    assert scaler.mean_ == pytest.approx([5, 20])
    assert scaled_train["Time"].tolist() == pytest.approx([-1, 1])
    assert scaled_train["Amount"].tolist() == pytest.approx([-1, 1])
    assert scaled_validation["Time"].tolist() == pytest.approx([3, 5])
    assert scaled_validation["Amount"].tolist() == pytest.approx([3, 5])
    pd.testing.assert_series_equal(scaled_validation["V1"], validation["V1"])
    pd.testing.assert_frame_equal(train, original_train)
    pd.testing.assert_frame_equal(validation, original_validation)


def test_save_outputs_keeps_original_labels_and_saves_fitted_scaler(tmp_path: Path) -> None:
    data = pd.DataFrame({"Time": [0, 10], "V1": [0.1, 0.2], "Amount": [10, 30], "Class": [0, 1]})
    features, target = split_features_target(data)
    scaler = StandardScaler().fit(features[SCALED_COLUMNS])
    processed = scale_features(features, scaler)
    processed["Class"] = target
    processed_dir = tmp_path / "processed"
    scaler_path = tmp_path / "models" / "scaler.joblib"

    save_outputs({"train": processed}, scaler, processed_dir, scaler_path)

    saved_data = pd.read_csv(processed_dir / "train.csv")
    saved_scaler = joblib.load(scaler_path)
    pd.testing.assert_frame_equal(saved_data, processed)
    pd.testing.assert_series_equal(saved_data["Class"], data["Class"])
    assert saved_scaler.feature_names_in_.tolist() == ["Time", "Amount"]
    assert saved_scaler.mean_ == pytest.approx([5, 20])
