# Planned machine learning workflow

FraudLens will compare supervised models for an imbalanced binary classification task. Each model will use the same data splits and evaluation criteria so the results can be compared fairly.

| Stage | Planned work |
| --- | --- |
| 1. Raw dataset | Obtain the public credit card transaction dataset and record its source and version. Keep the original file under `data/raw/`. |
| 2. Data validation | Check column names, types, missing values, duplicates, and allowed label values. Record any rows excluded and the reason. |
| 3. Exploratory data analysis | Summarize dataset size, class balance, and basic data quality. Use training data for detailed feature analysis that will inform model choices. |
| 4. Preprocessing | Apply fixed rules that do not learn from the data, such as parsing numeric columns. Define steps such as imputation and scaling here, then fit them on training data after the split. |
| 5. Train, validation, and test split | Use chronological splits if timestamps support them and each split has enough fraud examples. Otherwise, use a seeded stratified split and document the trade-off. Keep duplicate transactions from crossing splits. |
| 6. Baseline model | Train Logistic Regression as the first supervised model and record its validation metrics. |
| 7. Random Forest | Train a tree ensemble and compare it with the baseline using the same training and validation sets. |
| 8. XGBoost | Train and compare a boosted tree model using the same split and evaluation rules. |
| 9. Evaluation | Compare validation precision, recall, and average precision, which summarizes the precision–recall curve. Use confusion matrices to inspect false positives and false negatives at candidate thresholds. |
| 10. Threshold selection | Choose a cutoff using validation data based on the balance between missed fraud and false alerts. Freeze the model and cutoff before reporting final metrics on the held-out test set. |
| 11. SHAP explanation | Explain how features contributed to selected predictions. For anonymized inputs, report the feature names supplied in the dataset. |
| 12. Saved model | Save the fitted preprocessing and model with the input schema, decision threshold, and model version. Store generated artifacts locally under `models/`. |
| 13. FastAPI integration | Load the saved pipeline, validate incoming features, and return the score and decision. Add explanations when available. |

Any resampling will apply only to training data. Isolation Forest is planned as a separate anomaly detection experiment, and MLflow will track settings and results when introduced. See the [dataset plan](dataset.md) for label definitions and metric choices.
