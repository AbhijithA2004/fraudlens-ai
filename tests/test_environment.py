from importlib import import_module


def test_required_packages_import() -> None:
    packages = [
        "numpy",
        "pandas",
        "sklearn",
        "matplotlib",
        "joblib",
        "fastapi",
        "uvicorn",
        "pydantic",
        "dotenv",
        "pytest",
        "httpx",
    ]

    for package in packages:
        import_module(package)
