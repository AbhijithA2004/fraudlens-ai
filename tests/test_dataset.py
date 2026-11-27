from pathlib import Path

import pandas as pd
import pytest

from ml.load_data import load_data, show_quality_report
from ml.validate_data import validate_data


@pytest.fixture
def sample_data() -> pd.DataFrame:
    data = pd.DataFrame({"Time": [0, 1]})
    for number in range(1, 29):
        data[f"V{number}"] = [0.1, 0.2]
    data["Amount"] = [12.5, 20.0]
    data["Class"] = [0, 1]
    return data


def test_load_data_reads_csv(tmp_path: Path, sample_data: pd.DataFrame) -> None:
    path = tmp_path / "creditcard.csv"
    sample_data.to_csv(path, index=False)

    pd.testing.assert_frame_equal(load_data(path), sample_data)


def test_load_data_reports_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match=r"Download creditcard\.csv into data/raw/"):
        load_data(tmp_path / "creditcard.csv")


def test_validate_data_accepts_valid_rows(sample_data: pd.DataFrame) -> None:
    assert validate_data(sample_data) == []


def test_validate_data_rejects_empty_data(sample_data: pd.DataFrame) -> None:
    assert "The dataset is empty." in validate_data(sample_data.head(0))


def test_validate_data_reports_missing_columns(sample_data: pd.DataFrame) -> None:
    data = sample_data.drop(columns=["Amount", "V28", "Class"])

    errors = validate_data(data)

    assert "Missing required columns: Amount, V28" in errors
    assert "Missing target column: Class" in errors


@pytest.mark.parametrize("labels", [[0, 2], [0, None], [False, True]])
def test_validate_data_rejects_invalid_labels(
    sample_data: pd.DataFrame, labels: list[int | None]
) -> None:
    sample_data["Class"] = labels

    assert "Class must contain only numeric labels 0 and 1." in validate_data(sample_data)


def test_validate_data_reports_empty_columns(sample_data: pd.DataFrame) -> None:
    sample_data["V28"] = None

    assert "Completely empty columns: V28" in validate_data(sample_data)


def test_missing_values_and_duplicates_are_reported(
    sample_data: pd.DataFrame, capsys: pytest.CaptureFixture[str]
) -> None:
    data = pd.concat([sample_data, sample_data.head(1)], ignore_index=True)
    data.loc[1, "V1"] = float("nan")

    assert validate_data(data) == []
    show_quality_report(data)

    report = capsys.readouterr().out
    assert "Total missing values: 1" in report
    assert "V1" in report
    assert "Duplicate rows: 1" in report
