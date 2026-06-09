"""Statistical analysis and metrics for robotics experiments."""

import numpy as np
import pandas as pd


def rmse(actual: np.ndarray, predicted: np.ndarray) -> float:
    """Compute Root Mean Squared Error."""
    return float(np.sqrt(np.mean((actual - predicted) ** 2)))


def tracking_error(desired: np.ndarray, actual: np.ndarray) -> dict:
    """Compute trajectory tracking error metrics.

    Parameters
    ----------
    desired : np.ndarray, shape (N, 3)
        Desired positions (x, y, z).
    actual : np.ndarray, shape (N, 3)
        Actual positions (x, y, z).

    Returns
    -------
    dict with keys: mean_error, max_error, rmse, std_error
    """
    errors = np.linalg.norm(desired - actual, axis=1)
    return {
        "mean_error": float(np.mean(errors)),
        "max_error": float(np.max(errors)),
        "rmse": float(np.sqrt(np.mean(errors**2))),
        "std_error": float(np.std(errors)),
    }


def summarize_experiments(results: list[dict]) -> pd.DataFrame:
    """Create summary DataFrame from list of experiment result dicts."""
    return pd.DataFrame(results)
