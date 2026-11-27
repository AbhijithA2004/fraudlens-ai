# Proposed system architecture

FraudLens is planned as a React frontend and a FastAPI backend that runs a trained fraud detection pipeline. This diagram shows the planned prediction request and response.

```mermaid
flowchart LR
    User["User"] --> UI["React frontend"]
    UI -->|Submit transaction features| API["FastAPI backend"]
    API -->|Send validated features| Model["Fraud detection model"]
    Model -->|Return fraud score| API
    API -->|Return score and decision| UI
    UI --> Result["Prediction result"]
```

## Prediction request

1. The user selects or enters an example through the React interface using the feature values the model expects.
2. FastAPI validates the request against an input schema and passes the features to inference code in `ml/`.
3. The saved pipeline applies the same fitted preprocessing used for evaluation and then produces a fraud score.
4. FastAPI applies the selected decision threshold and returns the score and decision. React displays the result and, when available, its explanation.

Training will run separately. The backend will load the saved pipeline, feature schema, and threshold together so they correspond to the same model version. See the [planned ML workflow](ml_workflow.md).

## Supporting components

| Component | Planned role |
| --- | --- |
| PostgreSQL | Store prediction summaries and model version metadata through the backend. |
| MLflow | Record experiment parameters, evaluation metrics, and artifact versions during training. |
| SHAP | Explain how input features contributed to a model score. The backend can include the explanation in its response. |
| Docker | Package the application services for a repeatable local setup. |
| GitHub Actions | Run automated checks on repository changes. |
