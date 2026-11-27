# FraudLens progress

## Phase 1 — Project foundation

| Milestone | Status |
| --- | --- |
| 1. Environment and repository | Completed and committed as `7a21a8a`. |
| 2. Project structure | Completed and committed as `02ecde4`. |
| 3. Python environment and dependencies | Completed and committed as `c8d8e4a`. Added the dependency files, import smoke test, and [Windows setup guide](docs/environment.md). |
| 4. Project documentation and architecture | Completed and committed as `9739db8`. Expanded the README and documented the [proposed architecture](docs/architecture.md), [ML workflow](docs/ml_workflow.md), [dataset plan](docs/dataset.md), and [development roadmap](docs/roadmap.md). |
| 5. Dataset acquisition and loading | Completed and committed as `8af4b01`. Added the data folders, CSV loader, validator, synthetic-data tests, and [dataset setup instructions](docs/dataset.md). The raw CSV is available locally. |
| 6. Exploratory data analysis | Completed and committed as `3b9463d`. Analyzed the local CSV, generated four Matplotlib charts, and documented the [EDA results](docs/eda.md). |
| 7. Data preprocessing and split | Completed. Removed exact duplicates, saved the three stratified CSV splits and fitted scaler locally, and added [preprocessing documentation](docs/preprocessing.md) and tests. |

Milestone 4 validation covered Markdown structure, internal links, Mermaid flowchart syntax, and credential patterns. The Windows host environment was previously validated with Python 3.13.0, and the environment test passed successfully with 1 pytest test.

## Milestone 5 verification

Verified that Git can track the folder guides and that it ignores the raw CSV, downloaded archives, and processed data files. The local CSV passed schema validation during Milestone 6.

`python -m pytest` could not start because the sandbox was denied access to the host Python interpreter used by `.venv`. The new tests use synthetic data and can run before the real CSV is downloaded.

## Milestone 6 verification

Ran `python ml/eda.py` and the full pytest suite using a temporary Python 3.13.0 runtime with the project's installed dependencies. All 15 tests passed. Verified the four chart files and their documentation links. The raw CSV's SHA-256 hash stayed the same, and Git ignores the file.

## Milestone 7 verification

Removed 1,081 exact duplicates from 284,807 raw rows, leaving 283,726 rows. The training set contains 198,608 rows and 331 fraud cases (0.1667%). Validation and test each contain 42,559 rows and 71 fraud cases (0.1668%). All three CSVs contain 30 features and `Class`.

Verified that the saved scaler statistics match the training rows for `Time` and `Amount`, the splits are disjoint, and the saved CSVs preserve the other features and labels. The raw CSV's SHA-256 hash stayed the same. Git ignores the raw CSV, processed CSVs, and `models/scaler.joblib`.

All 21 pytest tests passed using the temporary Python 3.13.0 runtime and the project's installed dependencies.
