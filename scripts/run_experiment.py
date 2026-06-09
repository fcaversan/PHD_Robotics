"""Example: Run a basic simulation experiment."""

from pathlib import Path

import numpy as np
import yaml

from robotics.simulation.simulator import RobotSimulator, SimConfig


def main():
    # Load configuration
    config_path = Path(__file__).resolve().parents[1] / "configs" / "default.yaml"
    with open(config_path) as f:
        cfg = yaml.safe_load(f)

    # Setup simulation
    sim_cfg = SimConfig(
        dt=cfg["simulation"]["dt"],
        duration=cfg["simulation"]["duration"],
        seed=cfg["experiment"]["seed"],
    )

    sim = RobotSimulator(config=sim_cfg)
    results = sim.run()

    print(f"Simulation completed: {len(results)} steps")
    print(f"Time range: 0 -> {results[-1]['t']:.3f} s")


if __name__ == "__main__":
    main()
