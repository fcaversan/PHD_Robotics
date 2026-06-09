"""Data loading and preprocessing utilities."""

from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[3] / "data"


def load_experiment(filename: str, data_dir: Path = DATA_DIR / "raw") -> pd.DataFrame:
    """Load experimental data from CSV file."""
    filepath = data_dir / filename
    if not filepath.exists():
        raise FileNotFoundError(f"Data file not found: {filepath}")
    return pd.read_csv(filepath)


def save_results(df: pd.DataFrame, filename: str, data_dir: Path = DATA_DIR / "results") -> Path:
    """Save processed results to CSV."""
    data_dir.mkdir(parents=True, exist_ok=True)
    filepath = data_dir / filename
    df.to_csv(filepath, index=False)
    return filepath


def load_trajectory(filename: str, data_dir: Path = DATA_DIR / "raw") -> np.ndarray:
    """Load trajectory data as numpy array (Nx7: time, x, y, z, qx, qy, qz, qw)."""
    filepath = data_dir / filename
    return np.loadtxt(filepath, delimiter=",", skiprows=1)
