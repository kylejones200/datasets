"""Synthetic data for "Simulation and synthetic data in Time Series".

https://medium.com/@kyle-t-jones/simulation-and-synthetic-data-in-time-series-950f1582a2a2

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: simulated_series.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

np.random.seed(42)
white_noise = np.random.normal(loc=0, scale=1, size=500)

from statsmodels.tsa.arima_process import ArmaProcess

# Simulate AR(1) process
ar_params = [1, -0.7]  # AR(1) with phi=0.7
ma_params = [1]  # No MA component
ar_process = ArmaProcess(ar_params, ma_params)
ar_data = ar_process.generate_sample(nsample=500)

ar_params = [1]  # No AR component
ma_params = [1, 0.5]  # MA(1) with theta=0.5
ma_process = ArmaProcess(ar_params, ma_params)
ma_data = ma_process.generate_sample(nsample=500)

ar_params = [1, -0.5]  # AR(1) with phi=0.5
ma_params = [1, 0.4]   # MA(1) with theta=0.4
arima_process = ArmaProcess(ar_params, ma_params)
arima_data = np.cumsum(arima_process.generate_sample(nsample=500))  # Differencing (I)

time = np.arange(500)
trend_series = 0.05 * time + np.random.normal(loc=0, scale=1, size=500)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'white_noise': white_noise, 'ar1': ar_data, 'ma1': ma_data, 'arima111': arima_data,
              'trend': trend_series}).to_csv(OUT / 'simulated_series.csv', index_label='t')
