"""Synthetic data for "Moving Averages in Time Series Analysis".

https://medium.com/@kyle-t-jones/moving-averages-in-time-series-analysis-9739352378a5

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: small_series.csv, stock_prices.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd

data = [10, 12, 14, 13, 15, 16, 14, 13, 17, 18]
df = pd.DataFrame({'Value': data})

import numpy as np

def generate_stock_data(n_days, volatility=0.02, drift=0.001):
    np.random.seed(42)
    returns = np.random.normal(loc=drift, scale=volatility, size=n_days)
    price = 100 * np.exp(np.cumsum(returns))
    return price

# Generate 200 days of data
n_days = 200
dates = pd.date_range(start='2023-01-01', periods=n_days, freq='D')
prices = generate_stock_data(n_days)
df = pd.DataFrame({
    'Date': dates,
    'Price': prices
})

# --- save (added) ---
pd.DataFrame({'Value': data}).to_csv(OUT / 'small_series.csv', index_label='t')  # article's inline values
df.to_csv(OUT / 'stock_prices.csv', index=False)
