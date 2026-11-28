"""Synthetic data for "Modeling Asset Prices with Time Series and Stochastic Processes".

https://medium.com/@kyle-t-jones/modeling-asset-prices-with-time-series-and-stochastic-processes-743977631052

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: wiener.csv, gbm.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

def simulate_wiener_process(n_steps=1000, T=1.0):
    dt = T / n_steps
    increments = np.random.normal(0, np.sqrt(dt), size=n_steps)
    W = np.cumsum(increments)
    W = np.insert(W, 0, 0)  # Start at zero
    return W

# Simulate a geometric Brownian motion
def simulate_gbm(S0=100, mu=0.05, sigma=0.2, T=1.0, n_steps=1000):
    dt = T / n_steps
    W = simulate_wiener_process(n_steps, T)
    t = np.linspace(0, T, n_steps + 1)
    exponent = (mu - 0.5 * sigma**2) * t + sigma * W
    S = S0 * np.exp(exponent)
    return t, S

W = simulate_wiener_process()
t_W = np.linspace(0, 1, len(W))

t, S = simulate_gbm()

# --- save (added) ---
import pandas as pd
pd.DataFrame({'t': t_W, 'W': W}).to_csv(OUT / 'wiener.csv', index=False)
pd.DataFrame({'t': t, 'S': S}).to_csv(OUT / 'gbm.csv', index=False)
