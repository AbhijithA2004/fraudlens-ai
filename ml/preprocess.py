from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

if __package__:
    from .eda import class_counts, fraud_percentage
    from .load_data import TARGET_COLUMN, load_data
    from .validate_data import validate_data
else:
    from eda import class_counts, fraud_percentage
    from load_data import TARGET_COLUMN, load_data
    from validate_data import validate_data


ROOT_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = ROOT_DIR / "data" / "processed"
SCALER_PATH = ROOT_DIR / "models" / "scaler.joblib"
SCALED_COLUMNS = ["Time", "Amount"]
RANDOM_STATE = 42

DataSplit = tuple[pd.DataFrame, pd.Series]


def remove_duplicates(data: pd.DataFrame) -> pd.DataFrame:
    return data.drop_duplicates()


def split_features_target(data: pd.DataFrame) -> DataSplit:
    return data.drop(columns=TARGET_COLUMN), data[TARGET_COLUMN]


def split_data(features: pd.DataFrame, target: pd.Series) -> tuple[DataSplit, DataSplit, DataSplit]:
    if target.nunique() != 2:
        raise ValueError("Stratified splitting requires both normal and fraudulent transactions.")

    x_train, x_holdout, y_train, y_holdout = train_test_split(
        features, target, test_size=0.30, random_state=RANDOM_STATE, stratify=target
    )
    x_validation, x_test, y_validation, y_test = train_test_split(
        x_holdout, y_holdout, test_size=0.50, random_state=RANDOM_STATE, stratify=y_holdout
    )
    splits = (x_train, y_train), (x_validation, y_validation), (x_test, y_test)
    if any(labels.nunique() != 2 for _, labels in splits):
        raise ValueError("There are too few transactions in one class to keep both classes in each split.")

    return splits


def scale_features(features: pd.DataFrame, scaler: StandardScaler) -> pd.DataFrame:
    scaled = features.copy()
    scaled[SCALED_COLUMNS] = scaler.transform(features[SCALED_COLUMNS])
    return scaled


def show_split(name: str, data: pd.DataFrame) -> None:
    normal, fraud = class_counts(data)
    print(f"{name} feature shape: ({len(data)}, {len(data.columns) - 1})")
    print(f"{name} saved shape including Class: {data.shape}")
    print(f"Normal: {normal:,} | Fraud: {fraud:,} ({fraud_percentage(normal, fraud):.4f}%)")


def save_outputs(
    splits: dict[str, pd.DataFrame], scaler: StandardScaler, processed_dir: Path, scaler_path: Path
) -> None:
    processed_dir.mkdir(parents=True, exist_ok=True)
    scaler_path.parent.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(dir=processed_dir) as folder:
        temp_dir = Path(folder)
        paths = []
        for name, data in splits.items():
            filename = f"{name}.csv"
            temp_file = temp_dir / filename
            data.to_csv(temp_file, index=False)
            paths.append((temp_file, processed_dir / filename))

        temp_scaler = temp_dir / scaler_path.name
        joblib.dump(scaler, temp_scaler)
        paths.append((temp_scaler, scaler_path))

        for _, path in paths:
            if path.exists():
                copyfile(path, temp_dir / f"{path.name}.backup")

        published = []
        try:
            for temp_file, path in paths:
                temp_file.replace(path)
                published.append(path)
        except OSError:
            for path in reversed(published):
                backup = temp_dir / f"{path.name}.backup"
                if backup.exists():
                    backup.replace(path)
                else:
                    path.unlink()
            raise


def main() -> None:
    try:
        raw_data = load_data()
        errors = validate_data(raw_data)
        if errors:
            raise ValueError("\n".join(errors))
        if len(raw_data.select_dtypes(include="number").columns) != len(raw_data.columns):
            raise ValueError("Preprocessing requires numeric transaction features.")
        if not np.isfinite(raw_data.to_numpy()).all():
            raise ValueError("The dataset contains missing or infinite values.")

        data = remove_duplicates(raw_data)
        print(f"Original rows: {len(raw_data):,}")
        print(f"Exact duplicate rows removed: {len(raw_data) - len(data):,}")
        print(f"Rows after duplicate removal: {len(data):,}")

        features, target = split_features_target(data)
        train, validation, test = split_data(features, target)
        train_features, _ = train
        scaler = StandardScaler()
        scaler.fit(train_features[SCALED_COLUMNS])

        processed_splits = {}
        for name, (split_features, split_target) in zip(
            ("train", "validation", "test"), (train, validation, test)
        ):
            processed = scale_features(split_features, scaler)
            processed[TARGET_COLUMN] = split_target
            processed_splits[name] = processed
            show_split(name.capitalize(), processed)

        save_outputs(processed_splits, scaler, PROCESSED_DIR, SCALER_PATH)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Preprocessing failed: {error}") from None

    print(f"Processed splits saved to {PROCESSED_DIR}")
    print(f"Fitted scaler saved to {SCALER_PATH}")


if __name__ == "__main__":
    main()
