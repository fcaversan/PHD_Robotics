"""Tests for analysis metrics."""

import numpy as np

from robotics.analysis.metrics import rmse, tracking_error


def test_rmse_zero_error():
    a = np.array([1.0, 2.0, 3.0])
    assert rmse(a, a) == 0.0


def test_rmse_known_value():
    actual = np.array([1.0, 2.0, 3.0])
    predicted = np.array([1.0, 2.0, 4.0])
    result = rmse(actual, predicted)
    expected = np.sqrt(1 / 3)
    assert abs(result - expected) < 1e-10


def test_tracking_error():
    desired = np.array([[0, 0, 0], [1, 0, 0], [2, 0, 0]], dtype=float)
    actual = np.array([[0, 0.1, 0], [1, 0.1, 0], [2, 0.1, 0]], dtype=float)
    result = tracking_error(desired, actual)
    assert abs(result["mean_error"] - 0.1) < 1e-10
    assert "rmse" in result
    assert "max_error" in result
