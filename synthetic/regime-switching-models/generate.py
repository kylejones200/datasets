"""Synthetic data for "Regime Switching Models for Time Series Analysis in Python".

https://medium.com/@kyle-t-jones/regime-switching-models-for-time-series-analysis-in-python-aaee8398ef13

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: regime_series.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
n = 500
regimes = np.random.choice([0, 1], size=n, p=[0.7, 0.3])
data = np.array(np.random.normal(0, np.where(regimes == 0, 1, 5)))

# --- save (added) ---
pd.DataFrame({'regime': regimes, 'value': data}).to_csv(OUT / 'regime_series.csv', index_label='t')
