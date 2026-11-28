"""Synthetic data for "Testing Time Series Stationarity with KPSS and Dickey-Fuller".

https://medium.com/@kyle-t-jones/testing-time-series-stationarity-with-kpss-and-dickey-fuller-42fbee097d37

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: stationary_vs_random_walk.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
stationary_series = np.random.normal(loc=0, scale=1, size=500)
# Non-stationary time series (random walk)
non_stationary_series = np.cumsum(np.random.normal(loc=0, scale=1, size=500))
# Create a DataFrame for convenience
data = pd.DataFrame({
    "Stationary": stationary_series,
    "Non-Stationary": non_stationary_series
})

# --- save (added) ---
data.to_csv(OUT / 'stationary_vs_random_walk.csv', index_label='t')
