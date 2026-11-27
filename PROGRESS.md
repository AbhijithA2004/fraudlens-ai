# FraudLens progress

## Phase 1 — Project foundation

| Milestone | Status |
| --- | --- |
| 1. Environment and repository | Completed and committed as `7a21a8a`. |
| 2. Project structure | Completed and committed as `02ecde4`. |
| 3. Python environment and dependencies | Completed and committed as `c8d8e4a`. Added the dependency files, import smoke test, and [Windows setup guide](docs/environment.md). |
| 4. Project documentation and architecture | Completed and committed as `9739db8`. Expanded the README and documented the [proposed architecture](docs/architecture.md), [ML workflow](docs/ml_workflow.md), [dataset plan](docs/dataset.md), and [development roadmap](docs/roadmap.md). |
| 5. Dataset acquisition and loading | Completed and committed as `8af4b01`. Added the data folders, CSV loader, validator, synthetic-data tests, and [dataset setup instructions](docs/dataset.md). The raw CSV is available locally. |
| 6. Exploratory data analysis | Completed. Analyzed the local CSV, generated four Matplotlib charts, and documented the [EDA results](docs/eda.md). Added synthetic-data tests for class counts, fraud percentage, and correlation ranking. |

Milestone 4 validation covered Markdown structure, internal links, Mermaid flowchart syntax, and credential patterns. The Windows host environment was previously validated with Python 3.13.0, and the environment test passed successfully with 1 pytest test.

## Milestone 5 verification

Verified that Git can track the folder guides and that it ignores the raw CSV, downloaded archives, and processed data files. The local CSV passed schema validation during Milestone 6.

`python -m pytest` could not start because the sandbox was denied access to the host Python interpreter used by `.venv`. The new tests use synthetic data and can run before the real CSV is downloaded.

## Milestone 6 verification

Ran `python ml/eda.py` and the full pytest suite using a temporary Python 3.13.0 runtime with the project's installed dependencies. All 15 tests passed. Verified the four chart files and their documentation links. The raw CSV's SHA-256 hash stayed the same, and Git ignores the file.
