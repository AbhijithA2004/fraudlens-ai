# Data preprocessing

Run `python ml/preprocess.py` from the project root with the virtual environment active. The script reads `data/raw/creditcard.csv` and writes the splits and scaler to separate local paths.

## Exact duplicates

The raw dataset has **284,807 rows**. The script keeps the first occurrence of each exact row and removes **1,081 duplicates** before splitting, leaving **283,726 rows**. This reduces the chance that identical transactions appear in both the training and evaluation sets. The original CSV stays intact.

## Train, validation, and test sets

`Class` is the target. The other 30 columns are features. The script uses random state `42` to assign 70% of the data to training and 30% to a holdout, then divides the holdout equally into validation and test sets. Both steps are stratified by `Class`.

Fraud is rare, so stratification keeps the fraud rate close across the three sets. The resulting splits are random samples of the recorded period. The test set is reserved for final evaluation after model and threshold choices are fixed.

| Split | Share | Feature shape | Normal | Fraud | Fraud rate |
| --- | ---: | --- | ---: | ---: | ---: |
| Train | 70% | 198,608 × 30 | 198,277 | 331 | 0.1667% |
| Validation | 15% | 42,559 × 30 | 42,488 | 71 | 0.1668% |
| Test | 15% | 42,559 × 30 | 42,488 | 71 | 0.1668% |

## Scaling and leakage

`Time` and `Amount` have different units and ranges. `StandardScaler` puts them on a common scale using a mean and standard deviation for each column. The script keeps the original `V1` through `V28` values because the publisher already transformed them with PCA. Column names stay the same, and `Class` keeps its original labels.

The scaler learns its statistics from the training rows alone. It uses those same statistics to transform training, validation, and test rows. This prevents validation and test values from influencing the preprocessing learned during training.

## Saved files

| File | Contents |
| --- | --- |
| `data/processed/train.csv` | Training features and `Class` |
| `data/processed/validation.csv` | Validation features and `Class` |
| `data/processed/test.csv` | Held-out test features and `Class` |
| `models/scaler.joblib` | The fitted scaler for `Time` and `Amount`, in that order |

Each CSV has 31 columns, including `Class`. Keep the raw CSV, processed splits, and scaler local. Git ignores them because they contain or are generated from the source data and can be recreated with the script.
