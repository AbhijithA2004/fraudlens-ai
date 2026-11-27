# Credit card fraud dataset

## Source and columns

FraudLens uses the public **Credit Card Fraud Detection** dataset for educational machine learning. ULB and Worldline collected the data, and the ULB Machine Learning Group published it on Kaggle. The published file is `creditcard.csv`. [Credit Card Fraud Detection data card](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

Each row represents a card transaction. The loader expects the following columns.

| Column | Meaning |
| --- | --- |
| `Time` | Seconds elapsed since the first transaction in the dataset |
| `V1` through `V28` | Anonymized numerical features produced by principal component analysis (PCA) |
| `Amount` | Transaction amount |
| `Class` | Binary target. `0` means legitimate and `1` means fraudulent. |

## Download and check the CSV

The milestone sandbox could not connect to Kaggle. To set up the data locally, follow these steps.

1. Open the [Kaggle dataset page](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) and sign in if prompted.
2. Choose **Download** and save the dataset ZIP.
3. Extract `creditcard.csv` directly into the project's `data\raw\` folder. The resulting path should be `data/raw/creditcard.csv`.
4. Open Windows CMD in the project root and run the following commands.

```cmd
call .venv\Scripts\activate.bat
python ml/load_data.py
python -m ml.validate_data
```

The loader reports the shape, columns, class counts, missing values, and duplicate rows. The validator flags an empty dataset, missing required columns, invalid or missing labels, and completely empty columns. Partial missingness in feature columns and duplicate rows are reported for review. Both commands read the CSV and print reports.

## Class imbalance and evaluation

The data card reports 492 fraudulent transactions out of 284,807. A rule that predicts every transaction is legitimate would achieve about 99.8% accuracy and miss every fraud case. [Credit Card Fraud Detection data card](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

- **Precision** measures how many flagged transactions were actually fraudulent. Low precision means more legitimate transactions are flagged for review.
- **Recall** measures how many actual fraud cases were flagged. Low recall means more fraud cases are missed.

Use both metrics to compare decision thresholds. Report average precision to summarize the precision–recall curve and a confusion matrix to show the counts behind the chosen threshold.

## Privacy and local storage

Use the public anonymized file as provided and respect its license and attribution terms. Keep card numbers, account details, and personally identifying information out of the project. Use synthetic fixtures in tests and share aggregate statistics in documentation.

Keep downloaded archives and original files in `data/raw/` and derived files in `data/processed/`. Git tracks the folder guides and ignores the data files. Keeping raw data off GitHub avoids copying the dataset into repository history, keeps the repository small, and lets each developer obtain the data under the publisher's terms.
