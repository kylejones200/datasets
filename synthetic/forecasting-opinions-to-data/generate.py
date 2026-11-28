"""Synthetic data for "Forecasting in the Real World: Moving From Opinions to Data".

https://medium.com/@kyle-t-jones/forecasting-in-the-real-world-moving-from-opinions-to-data-2ebc24c98bbc

Reproduces the article's own data-generation code, copied verbatim from the
published article. Run: python generate.py
Writes: series.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd
np.random.seed(42)
n_periods = 100
time = np.arange(n_periods)
trend = 0.5 * time
seasonality = 10 * np.sin(2 * np.pi * time / 12)
noise = np.random.normal(scale=5, size=n_periods)
data = trend + seasonality + noise
ts = pd.Series(data, index=pd.date_range("2020-01-01", periods=n_periods, freq="ME"))

# --- save (added) ---
ts.to_csv(OUT / 'series.csv', index_label='date', header=['value'])
