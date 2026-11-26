# Python environment

Use 64-bit Python 3.13. The dependency versions were selected for Python 3.13.0 on Windows.

## Create and activate the virtual environment

Open Windows Command Prompt (CMD) in the project folder. Check that `python --version` reports Python 3.13 before creating the environment.

```cmd
python --version
python -m venv .venv
call .venv\Scripts\activate.bat
```

If `python` points to another version and the Windows Python launcher is available, use `py -3.13 -m venv .venv` to create the environment. Once activated, the prompt starts with `(.venv)` and `python` uses that environment.

## Install dependencies

Upgrade pip inside the virtual environment. Install the project dependencies from `requirements.txt` and the testing tools from `requirements-dev.txt`.

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m pip check
```

## Run the smoke test

```cmd
python -m pytest -q tests/test_environment.py
```

The test passes when all listed packages import successfully. If an import fails, pytest shows the exception for that package.

## Leave the virtual environment

```cmd
deactivate
```
