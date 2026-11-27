import pandas as pd

from ml.load_data import TARGET_COLUMN, load_data, show_quality_report


FEATURE_COLUMNS = ["Time", "Amount"] + [f"V{number}" for number in range(1, 29)]


def validate_data(data: pd.DataFrame) -> list[str]:
    errors = []

    if data.empty:
        errors.append("The dataset is empty.")

    missing_columns = [column for column in FEATURE_COLUMNS if column not in data.columns]
    if missing_columns:
        errors.append("Missing required columns: " + ", ".join(missing_columns))

    if TARGET_COLUMN not in data.columns:
        errors.append(f"Missing target column: {TARGET_COLUMN}")
    elif not data.empty:
        labels = data[TARGET_COLUMN]
        if (
            not pd.api.types.is_numeric_dtype(labels)
            or pd.api.types.is_bool_dtype(labels)
            or not labels.isin([0, 1]).all()
        ):
            errors.append(f"{TARGET_COLUMN} must contain only numeric labels 0 and 1.")

    if not data.empty:
        empty_columns = data.columns[data.isna().all()].tolist()
        if empty_columns:
            errors.append("Completely empty columns: " + ", ".join(empty_columns))

    return errors


def main() -> None:
    try:
        data = load_data()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not read dataset: {error}") from None

    show_quality_report(data)
    errors = validate_data(data)
    if errors:
        for error in errors:
            print(f"Validation error: {error}")
        raise SystemExit(1)

    print("Dataset validation passed.")


if __name__ == "__main__":
    main()
