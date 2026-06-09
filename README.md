# PHD Robotics

PhD research project: Data analysis and numerical simulation for robotics experiments.

## Setup

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install in development mode with all extras
pip install -e ".[sim,ml,dev]"
```

## Project Structure

```
PHD_Robotics/
├── src/robotics/          # Main package
│   ├── data/              # Data loading & preprocessing
│   ├── simulation/        # Simulation environments
│   ├── analysis/          # Metrics & statistical analysis
│   └── utils/             # Plotting & helper functions
├── notebooks/             # Jupyter notebooks for exploration
├── scripts/               # Runnable experiment scripts
├── tests/                 # Unit tests
├── data/
│   ├── raw/               # Raw experimental data
│   ├── processed/         # Cleaned/preprocessed data
│   └── results/           # Experiment outputs
├── configs/               # YAML configuration files
└── docs/                  # Documentation & notes
```

## Usage

```bash
# Run an experiment
python scripts/run_experiment.py

# Run tests
pytest

# Lint code
ruff check src/
```

## Notebooks

Place Jupyter notebooks in the `notebooks/` folder. The package is importable:

```python
from robotics.analysis.metrics import tracking_error
from robotics.simulation.simulator import RobotSimulator, SimConfig
from robotics.utils.plotting import plot_trajectory_3d
```
