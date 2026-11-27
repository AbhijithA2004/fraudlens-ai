import pandas as pd
import pytest

from ml.eda import class_counts, fraud_percentage, strongest_correlations


def test_class_counts() -> None:
    data = pd.DataFrame({"Class": [0, 0, 0, 1]})

    assert class_counts(data) == (3, 1)


def test_class_counts_include_zero_for_absent_class() -> None:
    data = pd.DataFrame({"Class": [0, 0]})

    assert class_counts(data) == (2, 0)


def test_fraud_percentage() -> None:
    assert fraud_percentage(3, 1) == pytest.approx(25.0)
    assert fraud_percentage(0, 0) == 0.0


def test_strongest_correlations_rank_by_magnitude_and_keep_sign() -> None:
    data = pd.DataFrame({
        "Class": [0, 0, 1, 1],
        "inverse": [3, 3, 0, 0],
        "weaker": [0, 1, 1, 2],
        "constant": [5, 5, 5, 5],
        "text": ["a", "a", "b", "b"],
    })

    correlations = strongest_correlations(data, limit=2)

    assert list(correlations.index) == ["inverse", "weaker"]
    assert correlations["inverse"] == pytest.approx(-1.0)
    assert correlations["weaker"] == pytest.approx(2**-0.5)
