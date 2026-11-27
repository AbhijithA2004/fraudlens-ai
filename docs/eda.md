# Exploratory data analysis

These results were calculated from the local `data/raw/creditcard.csv`. Run `python ml/eda.py` from the project root to reproduce the console report and four charts.

## Dataset size and quality

| Measure | Result |
| --- | ---: |
| Rows | 284,807 |
| Columns | 31 |
| Normal transactions (`Class = 0`) | 284,315 |
| Fraudulent transactions (`Class = 1`) | 492 |
| Fraud percentage | 0.1727% |
| Missing values | 0 |
| Duplicate rows | 1,081 |

The duplicate count excludes the first occurrence of each repeated row. The analysis used the raw file as provided, including duplicates.

The chart uses a logarithmic count axis so both classes are visible. The labels show the exact counts.

![Log-scale bar chart of 284,315 normal and 492 fraudulent transactions](images/fraud_distribution.png)

## Transaction amounts

| Class | Median | Mean | 75th percentile | Maximum |
| --- | ---: | ---: | ---: | ---: |
| Normal | 22.00 | 88.29 | 77.05 | 25,691.16 |
| Fraud | 9.25 | 122.21 | 105.89 | 2,125.87 |

Fraudulent transactions had a lower median amount and a higher mean and 75th percentile. The higher fraud mean shows how larger amounts can influence the average even when the typical transaction is small.

Each curve shows the percentage of its own class at or below a given amount. This gives both classes the same vertical scale. The amount axis is linear near zero and logarithmic at larger values.

![Cumulative amount distributions for normal and fraudulent transactions](images/amount_distribution.png)

## Transaction time

`Time` spans 0 to 172,792 seconds, just under 48 hours after the first transaction. Activity varied across the recording period. The busiest hour started 21 hours after the first transaction and contained 9,895 transactions. The quietest hour started 4 hours after the first transaction and contained 1,082.

![Hourly transaction counts over 48 hours from the first transaction](images/transactions_over_time.png)

## Features most correlated with fraud

| Feature | Pearson correlation with `Class` |
| --- | ---: |
| `V17` | −0.3265 |
| `V14` | −0.3025 |
| `V12` | −0.2606 |
| `V10` | −0.2169 |
| `V16` | −0.1965 |

The chart ranks the ten largest correlations by absolute value and shows their signs. A negative value means higher feature values tended to occur with the normal label in this sample. The `V` features are anonymized, and these correlations describe linear associations only.

![Ten numeric features ranked by absolute Pearson correlation with the fraud label](images/fraud_correlations.png)

## Implications for modeling

An always-normal prediction would be about 99.83% accurate while detecting zero fraud cases. Precision will show how many alerts are correct, recall will show how much fraud is caught, and average precision will summarize performance across thresholds. See the [planned ML workflow](ml_workflow.md).
