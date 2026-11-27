from pathlib import Path

import pandas as pd


DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "raw" / "creditcard.csv"
TARGET_COLUMN = "Class"


def load_data(path: Path = DATASET_PATH) -> pd.DataFrame:
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset file not found at {path}. Download creditcard.csv into data/raw/."
        ) from None


def show_quality_report(data: pd.DataFrame) -> None:
    missing = data.isna().sum()
    print(f"Total missing values: {missing.sum()}")
    if missing.any():
        print("Missing values by column:")
        print(missing[missing > 0].to_string())

    print(f"Duplicate rows: {data.duplicated().sum()}")


def main() -> None:
    try:
        data = load_data()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not read dataset: {error}") from None

    print(f"Dataset shape (rows, columns): {data.shape}")
    print("Columns:", ", ".join(data.columns))

    if TARGET_COLUMN in data.columns:
        print(f"Fraud label distribution ({TARGET_COLUMN}):")
        print(data[TARGET_COLUMN].value_counts(dropna=False).to_string())
    else:
        print(f"Fraud label distribution unavailable. Missing target column {TARGET_COLUMN}.")

    show_quality_report(data)


if __name__ == "__main__":
    main()
