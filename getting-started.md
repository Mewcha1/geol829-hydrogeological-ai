# Getting started: scientific Python and Jupyter

## Prerequisites

Review Darcy's law, aquifer storage, the water balance, basic probability, regression and matrix notation. No advanced programming is assumed. You will need to understand arrays, tables, plotting, functions and reproducible random number generation before fitting models.

## Option A: local JupyterLab

Install Python 3.11, download or clone the repository, open a terminal at its root and run:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

Open the notebook in `labs/`, select the environment's Python kernel and use **Restart Kernel and Run All Cells**. PyTorch uses CPU in the included examples; no GPU is required. The dependency installation may be large. For lectures that do not use deep learning, install only numpy, pandas, scipy, matplotlib, scikit-learn, jupyterlab and ipywidgets; add xgboost, torch and shap as needed.

## Option B: browser-based computation

Once the public repository is published, use the Binder or Colab launch control on a notebook page. Binder may take time to provision and has session limits; Colab may require a Google account and package installation. Every lab defines its own data and is independent of external files. On Colab, install a missing package with `%pip install package-name`, then restart if required. Download notebooks for offline work.

## First Python example

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
rain = np.array([0, 10, 25, 5, 40])  # mm/day
recharge = 0.15 * rain               # illustrative fraction, not a calibrated model
pd.DataFrame({'rain_mm': rain, 'recharge_mm': recharge})
```

Change the fraction, compare cumulative totals, and explain why actual recharge depends on soil, antecedent moisture, evapotranspiration, preferential flow and groundwater depth.

## Reproducibility checklist

Record data source and date, observation units and datum, data exclusions, feature definitions, split strategy, package versions, seeds, fitted transformations, hyperparameters and limitations. Do not fit a preprocessing step to test data. Save your notebook with outputs and include a short scientific interpretation of each result.

## Helpful documentation

[Python tutorial](https://docs.python.org/3/tutorial/) · [NumPy](https://numpy.org/doc/stable/user/) · [pandas](https://pandas.pydata.org/docs/) · [scikit-learn](https://scikit-learn.org/stable/user_guide.html) · [PyTorch tutorials](https://pytorch.org/tutorials/) · [QGIS training](https://docs.qgis.org/latest/en/docs/training_manual/) · [Earth Engine](https://developers.google.com/earth-engine/guides) · [Jupyter Book v1](https://jupyter-book.readthedocs.io/v1/intro.html).
