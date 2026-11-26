# FraudLens development guide

## Scope and standards

- Work on the requested phase and milestone. Record completed work, verification results, and blockers in `PROGRESS.md`.
- Reuse existing interfaces and keep modules focused. Use readable names, type hints for public Python functions, and explicit request and response schemas for API boundaries.
- Keep business logic out of API handlers and UI components. Validate inputs at the boundary and handle failures with actionable errors. Keep sensitive transaction details out of logs and error responses.
- Read environment-specific settings from environment variables. Document variable names in `.env.example` using placeholders.
- Train and evaluate with reproducible runs. Record dataset version, split strategy, seed, feature schema, and metrics. Fit preprocessing on training data and apply the same transformations during evaluation and inference.

## Project architecture

| Path | Responsibility |
| --- | --- |
| `backend/` | FastAPI endpoints, request and response schemas, application services, and storage integration |
| `frontend/` | React and Tailwind CSS UI and API integration |
| `ml/` | Data preparation, feature transformations, training, evaluation, inference, explanations, and experiment tracking |
| `data/` | Local raw and processed datasets |
| `notebooks/` | Exploratory data analysis and experiment notes |
| `models/` | Local trained models and inference artifacts |
| `tests/` | Automated tests, with fixtures that use synthetic data |
| `docs/` | Architecture decisions, data specifications, and operational documentation |
| `scripts/` | Repeatable development and project maintenance commands |
| `.github/workflows/` | GitHub Actions workflows |

The backend calls reusable inference code in `ml/`. The frontend accesses scoring through the API. Put reusable preprocessing and experiment code in `ml/` so notebooks and production code can share it.

## Testing and verification

- Run the relevant automated checks before committing. Use the repository's configured test, lint, and formatting commands as they become available.
- Cover changes to behavior with focused tests, including invalid inputs and failure paths. Check both training and inference when changing shared preprocessing or feature schemas.
- Keep tests reproducible and runnable with synthetic fixtures. Use isolated services for integration tests and reserve live credentials for environments configured for that purpose.
- Record checks that could not run and the reason in `PROGRESS.md`.

## Git workflow

- Make one focused commit for each completed milestone. Use the requested commit message or a descriptive Conventional Commit message when none is provided.
- Review `git status` and the staged diff. Stage only the files for the milestone and preserve unrelated changes.
- Keep credentials, local environment files, virtual environments, datasets, generated binaries, and experiment outputs out of Git. Clear notebook outputs before committing notebooks.
- Keep history intact and obtain authorization before pushing to a remote.
