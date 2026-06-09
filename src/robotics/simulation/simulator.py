"""Robot simulation environment."""

from dataclasses import dataclass, field

import numpy as np


@dataclass
class SimConfig:
    """Simulation configuration parameters."""

    dt: float = 0.001  # Time step (s)
    duration: float = 10.0  # Simulation duration (s)
    gravity: np.ndarray = field(default_factory=lambda: np.array([0, 0, -9.81]))
    seed: int = 42


class RobotSimulator:
    """Base class for robot simulation experiments."""

    def __init__(self, config: SimConfig | None = None):
        self.config = config or SimConfig()
        self.rng = np.random.default_rng(self.config.seed)
        self.t = 0.0
        self.history: list[dict] = []

    @property
    def n_steps(self) -> int:
        return int(self.config.duration / self.config.dt)

    def reset(self):
        """Reset simulation to initial state."""
        self.t = 0.0
        self.history.clear()

    def step(self) -> dict:
        """Advance simulation by one time step. Override in subclass."""
        self.t += self.config.dt
        state = {"t": self.t}
        self.history.append(state)
        return state

    def run(self) -> list[dict]:
        """Run full simulation."""
        self.reset()
        for _ in range(self.n_steps):
            self.step()
        return self.history
