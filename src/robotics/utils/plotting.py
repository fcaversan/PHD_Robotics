"""Plotting utilities for robotics experiments."""

import matplotlib.pyplot as plt
import numpy as np


def plot_trajectory_3d(
    positions: np.ndarray,
    title: str = "Robot Trajectory",
    labels: list[str] | None = None,
    save_path: str | None = None,
):
    """Plot 3D trajectory.

    Parameters
    ----------
    positions : np.ndarray, shape (N, 3) or list of arrays
        Trajectory positions.
    """
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")

    if isinstance(positions, list):
        for i, pos in enumerate(positions):
            label = labels[i] if labels else f"Trajectory {i}"
            ax.plot(pos[:, 0], pos[:, 1], pos[:, 2], label=label)
    else:
        ax.plot(positions[:, 0], positions[:, 1], positions[:, 2])

    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")
    ax.set_title(title)
    if labels:
        ax.legend()

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig, ax


def plot_time_series(
    time: np.ndarray,
    signals: dict[str, np.ndarray],
    title: str = "Time Series",
    ylabel: str = "Value",
    save_path: str | None = None,
):
    """Plot multiple time series signals."""
    fig, ax = plt.subplots(figsize=(12, 5))
    for name, signal in signals.items():
        ax.plot(time, signal, label=name)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    return fig, ax
