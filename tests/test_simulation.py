"""Tests for simulator."""

from robotics.simulation.simulator import RobotSimulator, SimConfig


def test_simulator_runs():
    config = SimConfig(dt=0.01, duration=1.0)
    sim = RobotSimulator(config)
    results = sim.run()
    assert len(results) == 100


def test_simulator_reset():
    sim = RobotSimulator(SimConfig(dt=0.1, duration=0.5))
    sim.run()
    sim.reset()
    assert sim.t == 0.0
    assert len(sim.history) == 0
