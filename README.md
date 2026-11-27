# FraudLens – Explainable AI Fraud Detection Platform

FraudLens is a portfolio project under development. It aims to score the fraud risk of credit card transactions and show which input features influenced each prediction.

## Problem statement

Fraudulent transactions are rare. A model can score highly on accuracy while missing fraud, and flagging too many legitimate transactions creates unnecessary reviews. FraudLens will study how different models and decision thresholds balance those two outcomes.

## Objectives

- Compare models on the same data splits using metrics suited to rare fraud cases.
- Choose a decision threshold that balances catching fraud with limiting false alerts.
- Explain individual predictions and demonstrate scoring through a small web app.

## Planned features

- Supervised fraud scoring with Logistic Regression, Random Forest, and XGBoost, plus an Isolation Forest experiment for anomaly detection.
- SHAP explanations for individual predictions and MLflow tracking for experiments.
- A prediction API and dashboard that display a risk score, decision, and explanation when available.

## Technology stack

| Area | Tools |
| --- | --- |
| Data and modeling | Python, NumPy, pandas, scikit-learn, Matplotlib, joblib, and planned XGBoost |
| Explainability and tracking | SHAP and MLflow |
| API and storage | FastAPI, Pydantic, Uvicorn, and PostgreSQL |
| Frontend | React and Tailwind CSS |
| Testing and delivery | pytest, HTTPX, Docker, and GitHub Actions |

## Current project status

The project foundation includes the repository scaffold, Python dependency files, a package import smoke test, and design documentation. Dataset acquisition, model training, and application development are planned. Milestone details are tracked in [PROGRESS.md](PROGRESS.md).

## Project structure

| Path | Purpose |
| --- | --- |
| `backend/`, `frontend/` | Planned API and dashboard |
| `ml/`, `notebooks/` | Reusable ML code and exploratory analysis |
| `data/`, `models/` | Local datasets and trained artifacts |
| `tests/` | Automated checks |
| `docs/`, `scripts/` | Project documentation and repeatable commands |
| `.github/workflows/` | Planned automation |

Keep local datasets, trained model binaries, virtual environments, and credentials out of Git.

## Proposed system architecture

The user submits transaction features in React. FastAPI validates the input, calls the fraud model, and returns the score and decision for React to display. The [architecture guide](docs/architecture.md) shows the request and response flow and how the supporting tools fit.

## Proposed machine learning workflow

Validate and explore the data, prepare a consistent input format, and split it into training, validation, and test sets. Fit preprocessing on training data and compare a Logistic Regression baseline with Random Forest and XGBoost. Choose the threshold on validation data, evaluate once on held-out test data, and save the selected pipeline for the API. See the [workflow guide](docs/ml_workflow.md) for the full sequence.

## Installation

Use 64-bit Python 3.13. Open Windows Command Prompt in the project root and run the following commands.

```cmd
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

See the [environment guide](docs/environment.md) for version checks and activation details.

## Running tests

With the virtual environment active, run the existing package import smoke test.

```cmd
python -m pytest -q
```

## Development roadmap

Project foundation is complete. Dataset acquisition and exploratory analysis come next, followed by preprocessing, modeling, explainability, application development, and delivery. See the [12-phase roadmap](docs/roadmap.md).

## Dataset plan

The candidate is a public, anonymized credit card fraud dataset. Raw files will live in `data/raw/` and stay out of Git. The [dataset plan](docs/dataset.md) describes the candidate, labels, evaluation concerns, and local storage.

## Limitations

The planned evaluation uses a historical dataset from a limited time period. Performance on that sample may differ from performance on other transaction populations or newer fraud patterns. Explanations for anonymized features can show their effect on a prediction, while their original business meaning remains unknown.

## Future work

After the core system is working, explore performance on a newer dataset, ways to detect changes in transaction patterns over time, and thresholds based on the costs of missed fraud and false alerts.
