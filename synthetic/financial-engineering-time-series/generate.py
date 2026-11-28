"""Synthetic data for "Financial Engineering and Time Series Analytics".

https://medium.com/@kyle-t-jones/financial-engineering-and-time-series-analytics-560f024db271

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: prices.csv, lstm_random_inputs.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import pandas as pd

df = pd.DataFrame({'price': [100, 102, 105, 107, 110, 115]})

X_train = np.random.rand(100, 10, 1)  # Simulated time series data
y_train = np.random.rand(100, 1)

# --- save (added) ---
df.to_csv(OUT / 'prices.csv', index_label='t')  # article's inline prices
out = pd.DataFrame(X_train.reshape(100, 10), columns=[f'x{i}' for i in range(10)]); out['y'] = y_train[:, 0]
out.to_csv(OUT / 'lstm_random_inputs.csv', index=False)
