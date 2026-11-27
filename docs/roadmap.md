# Development roadmap

| Phase | Status | Scope |
| --- | --- | --- |
| 1. Project foundation | Complete | Repository setup, directory structure, Python dependency files, import smoke test, and project design documentation. |
| 2. Dataset and EDA | Planned | Acquire the public dataset, validate its schema, and summarize class balance and data quality. |
| 3. Preprocessing | Planned | Create reproducible data splits and fit feature transformations on training data. |
| 4. Baseline machine learning | Planned | Train Logistic Regression and document its evaluation. |
| 5. Advanced models | Planned | Compare Random Forest and XGBoost, explore Isolation Forest, track experiments with MLflow, and select a decision threshold. |
| 6. Explainable AI | Planned | Use SHAP to explain selected predictions from the chosen model. |
| 7. FastAPI backend | Planned | Load the model pipeline and expose validated prediction endpoints. |
| 8. Database | Planned | Use PostgreSQL to store prediction summaries and model metadata. |
| 9. React frontend | Planned | Build the React and Tailwind CSS dashboard for submitting examples and reading predictions. |
| 10. Testing | Planned | Expand coverage of preprocessing, inference, API behavior, and the end-to-end workflow. |
| 11. Docker and CI | Planned | Package services with Docker and automate checks with GitHub Actions. |
| 12. Final documentation | Planned | Publish reproduction steps, evaluation results, and a demo guide. |

See [PROGRESS.md](../PROGRESS.md) for the status of individual foundation milestones.
