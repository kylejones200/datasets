"""Synthetic data for "Exploring Volatility with ARCH Models for Time Series Forecasting in Python".

https://medium.com/@kyle-t-jones/exploring-volatility-with-arch-models-for-time-series-forecasting-in-python-53966b72c1ce

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: arch_returns.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)

# Simulate returns with volatility clustering
n = 1000
omega = 0.1
alpha = 0.8

errors = np.random.normal(size=n)
volatility = np.zeros(n)
returns = np.zeros(n)

for t in range(1, n):
    volatility[t] = np.sqrt(omega + alpha * errors[t-1]**2)
    returns[t] = volatility[t] * np.random.normal()

# Create a DataFrame
data = pd.DataFrame({"returns": returns, "volatility": volatility})

# --- save (added) ---
data.to_csv(OUT / 'arch_returns.csv', index_label='t')
