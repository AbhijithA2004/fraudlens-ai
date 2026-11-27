# Dataset plan

## Candidate dataset

FraudLens plans to use a public credit card fraud dataset for educational machine learning. The candidate is the anonymized ULB/Worldline dataset, published on Kaggle by the ULB Machine Learning Group. It contains labeled card transactions from a two-day period, with an amount, elapsed time, and numerical features anonymized using principal component analysis (PCA). [Credit Card Fraud Detection data card](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

Each row represents a transaction. The candidate dataset uses the `Class` column for the label.

| Label | Meaning |
| --- | --- |
| `0` | Legitimate transaction |
| `1` | Fraudulent transaction |

## Class imbalance and evaluation

The data card reports 492 fraudulent transactions out of 284,807. A rule that predicts every transaction is legitimate would achieve about 99.8% accuracy and miss every fraud case. [Credit Card Fraud Detection data card](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

- **Precision** measures how many flagged transactions were actually fraudulent. Low precision means more legitimate transactions are flagged for review.
- **Recall** measures how many actual fraud cases were flagged. Low recall means more fraud cases are missed.

Use both metrics to compare decision thresholds. Report average precision to summarize the precision–recall curve and a confusion matrix to show the counts behind the chosen threshold.

## Privacy and local storage

Use the public anonymized file as provided and respect its license and attribution terms. Keep card numbers, account details, and personally identifying information out of the project. Use synthetic fixtures in tests and share aggregate statistics in documentation.

Keep downloaded archives and original files in `data/raw/` and derived files in `data/processed/`. Git ignores the contents of these directories. Keeping raw data off GitHub avoids copying the dataset into repository history, keeps the repository small, and lets each developer obtain the data under the publisher's terms.

Actual dataset acquisition takes place in the next milestone. At that point, record the source, version, and access terms, then verify the downloaded file against the published schema.
