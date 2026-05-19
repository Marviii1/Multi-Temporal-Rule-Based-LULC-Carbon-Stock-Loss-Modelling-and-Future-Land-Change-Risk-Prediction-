import numpy as np

from src.decision_support.standardize import min_max_standardize
from src.decision_support.weights import weighted_overlay


def test_min_max_standardize_benefit_and_cost():
    values = np.array([0, 5, 10])
    np.testing.assert_allclose(min_max_standardize(values), np.array([0, 0.5, 1]))
    np.testing.assert_allclose(min_max_standardize(values, benefit=False), np.array([1, 0.5, 0]))


def test_weighted_overlay():
    criteria = {"a": np.array([1.0, 0.0]), "b": np.array([0.0, 1.0])}
    result = weighted_overlay(criteria, {"a": 0.75, "b": 0.25})
    np.testing.assert_allclose(result, np.array([0.75, 0.25]))
