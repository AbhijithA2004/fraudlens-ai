from pathlib import Path

import numpy as np
import pandas as pd

if __package__:
    from .load_data import TARGET_COLUMN, load_data, show_quality_report
else:
    from load_data import TARGET_COLUMN, load_data, show_quality_report


IMAGE_DIR = Path(__file__).resolve().parent.parent / "docs" / "images"
NORMAL_COLOR = "#236e76"
FRAUD_COLOR = "#b64c35"


def class_counts(data: pd.DataFrame) -> tuple[int, int]:
    counts = data[TARGET_COLUMN].value_counts()
    return int(counts.get(0, 0)), int(counts.get(1, 0))


def fraud_percentage(normal_count: int, fraud_count: int) -> float:
    total = normal_count + fraud_count
    if total == 0:
        return 0.0
    return fraud_count / total * 100


def strongest_correlations(data: pd.DataFrame, limit: int = 10) -> pd.Series:
    correlations = data.corr(numeric_only=True)[TARGET_COLUMN].drop(TARGET_COLUMN).dropna()
    strongest = correlations.abs().nlargest(limit)
    return correlations.loc[strongest.index]


def _new_chart():
    from matplotlib.figure import Figure

    figure = Figure(figsize=(8, 4.5), layout="constrained")
    axis = figure.subplots()
    axis.set_axisbelow(True)
    return figure, axis


def save_class_chart(normal_count: int, fraud_count: int) -> None:
    figure, axis = _new_chart()
    bars = axis.bar(["Normal", "Fraud"], [normal_count, fraud_count],
                    color=[NORMAL_COLOR, FRAUD_COLOR], width=0.5)
    axis.bar_label(bars, fmt="{:,.0f}", padding=4)
    axis.set(title="Normal vs fraudulent transactions", xlabel="Transaction class")
    if normal_count > 0 and fraud_count > 0:
        axis.set_yscale("log")
        axis.set_ylabel("Transaction count (log scale)")
    else:
        axis.set_ylabel("Transaction count")
    axis.grid(axis="y", alpha=0.25)
    axis.margins(y=0.15)
    figure.savefig(IMAGE_DIR / "fraud_distribution.png", dpi=150)


def save_amount_chart(data: pd.DataFrame) -> None:
    figure, axis = _new_chart()
    for label, name, color in [(0, "Normal", NORMAL_COLOR), (1, "Fraud", FRAUD_COLOR)]:
        amounts = data.loc[data[TARGET_COLUMN] == label, "Amount"].dropna().sort_values()
        if amounts.empty:
            continue
        percentages = np.arange(1, len(amounts) + 1) / len(amounts) * 100
        axis.step(amounts, percentages, where="post", label=name, color=color, linewidth=2)

    axis.set_xscale("symlog", linthresh=1)
    axis.set(title="Transaction amounts by class", xlabel="Transaction amount (symlog scale)",
             ylabel="Percent of class at or below amount", ylim=(0, 101))
    axis.grid(alpha=0.25)
    axis.legend(loc="lower right")
    figure.savefig(IMAGE_DIR / "amount_distribution.png", dpi=150)


def save_time_chart(data: pd.DataFrame) -> None:
    hours = data["Time"].dropna() / 3600
    first_hour = int(np.floor(hours.min()))
    last_hour = int(np.floor(hours.max())) + 1

    figure, axis = _new_chart()
    axis.hist(hours, bins=range(first_hour, last_hour + 1), color=NORMAL_COLOR,
              edgecolor="white", linewidth=0.5)
    axis.set(title="Transaction activity by elapsed hour",
             xlabel="Hours since first transaction", ylabel="Transactions per hour")
    axis.grid(axis="y", alpha=0.25)
    figure.savefig(IMAGE_DIR / "transactions_over_time.png", dpi=150)


def save_correlation_chart(correlations: pd.Series) -> None:
    figure, axis = _new_chart()
    colors = [NORMAL_COLOR if value >= 0 else FRAUD_COLOR for value in correlations]
    axis.barh(correlations.index, correlations, color=colors)
    axis.invert_yaxis()
    axis.axvline(0, color="0.35", linewidth=1)
    axis.set(title="Features most correlated with fraud",
             xlabel="Pearson correlation with Class", ylabel="Feature")
    axis.grid(axis="x", alpha=0.25)
    figure.savefig(IMAGE_DIR / "fraud_correlations.png", dpi=150)


def main() -> None:
    try:
        data = load_data()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not read dataset: {error}") from None

    if data.empty:
        raise SystemExit("The dataset is empty.")
    for column in [TARGET_COLUMN, "Amount", "Time"]:
        if column not in data.columns or not pd.api.types.is_numeric_dtype(data[column]):
            raise SystemExit(f"EDA requires a numeric {column} column.")
        if data[column].isna().all():
            raise SystemExit(f"The {column} column is empty.")

    normal_count, fraud_count = class_counts(data)
    if normal_count + fraud_count != len(data) or pd.api.types.is_bool_dtype(data[TARGET_COLUMN]):
        raise SystemExit("Class must contain only numeric labels 0 and 1.")

    print(f"Dataset shape (rows, columns): {data.shape}")
    print("Columns:", ", ".join(data.columns))
    print("\nDataset information")
    data.info()
    print("\nDescriptive statistics")
    print(data.describe().T.round(3).to_string())
    print(f"\nNormal transactions: {normal_count:,}")
    print(f"Fraudulent transactions: {fraud_count:,}")
    print(f"Fraud percentage: {fraud_percentage(normal_count, fraud_count):.4f}%")
    show_quality_report(data)

    print("\nTransaction amount statistics by class (0 = normal, 1 = fraud)")
    print(data.groupby(TARGET_COLUMN)["Amount"].describe().round(2).to_string())
    print("\nTransaction time statistics (elapsed seconds)")
    print(data["Time"].describe().round(2).to_string())
    correlations = strongest_correlations(data)
    print("\nStrongest Pearson correlations with Class")
    print(correlations.round(4).to_string())

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    save_class_chart(normal_count, fraud_count)
    save_amount_chart(data)
    save_time_chart(data)
    save_correlation_chart(correlations)
    print(f"\nCharts saved to {IMAGE_DIR}")


if __name__ == "__main__":
    main()
