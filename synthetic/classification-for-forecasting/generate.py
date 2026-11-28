"""Synthetic data for "Using Classification Model for Time Series Forecasting with Python".

https://medium.com/@kyle-t-jones/using-classification-model-for-time-series-forecasting-with-python-d74a1021a5c4

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: features_target.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(42)

# Generate synthetic time series (random walk with drift)
n_samples = 500
data = pd.Series(np.cumsum(np.random.randn(n_samples) + 0.1))

# Create features (no current value to avoid leakage)
df = pd.DataFrame({
    'value': data,
    'lag_1': data.shift(1),
    'lag_2': data.shift(2),
    'lag_3': data.shift(3),
    'rate_of_change': data.diff(),
    'acceleration': data.diff().diff(),
    'rolling_mean_5': data.shift(1).rolling(window=5).mean(),
    'rolling_std_5': data.shift(1).rolling(window=5).std()
})

# Target: 1 if next value increases, 0 if decreases
df['target'] = (data.shift(-1) > data).astype(int)
df = df.dropna()

# --- save (added) ---
df.to_csv(OUT / 'features_target.csv', index_label='t')
