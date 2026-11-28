"""Synthetic data for "Bayesian ARIMA for time series analysis in Python".

https://medium.com/@kyle-t-jones/bayesian-arima-for-time-series-analysis-in-python-aabbfe41dcf0

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: linear_trend.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)
n = 100
x = np.arange(n)
y = 5 + 0.5 * x + np.random.normal(0, 2, n)  # Linear trend with noise

# --- save (added) ---
import pandas as pd
pd.DataFrame({'x': x, 'y': y}).to_csv(OUT / 'linear_trend.csv', index=False)
