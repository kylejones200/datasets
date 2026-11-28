"""Synthetic data for "Manifolds and the Geometry of Dynamics for Time Series Analysis".

https://medium.com/@kyle-t-jones/manifolds-and-the-geometry-of-dynamics-for-time-series-analysis-48886b60126d

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: lorenz.csv, ccm_pair.csv, stock_bond.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

from scipy.integrate import solve_ivp

def lorenz_system(t, state, sigma=10, beta=8/3, rho=28):
    x, y, z = state
    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z
    return [dx, dy, dz]

t_span = (0, 40)
initial_state = [1.0, 1.0, 1.0]
t_eval = np.linspace(0, 40, 10000)
solution = solve_ivp(lorenz_system, t_span, initial_state, t_eval=t_eval)
time_series = solution.y[0]

lorenz = solution  # (added)

np.random.seed(42)
t = np.linspace(0, 20, 1000)
source_series = np.sin(t) + 0.1 * np.random.randn(len(t))
target_series = np.sin(t - np.pi / 4) + 0.2 * np.random.randn(len(t))

t_ccm = t  # (added)

np.random.seed(42)
t = np.linspace(0, 100, 1000)
stock_index = np.sin(t) + 0.05 * np.random.randn(len(t))  # Stock index with noise
bond_yield = np.sin(t - np.pi / 6) + 0.05 * np.random.randn(len(t))  # Bond yield, lagged by phase shift

# --- save (added) ---
import pandas as pd
pd.DataFrame({'t': lorenz.t, 'x': lorenz.y[0], 'y': lorenz.y[1], 'z': lorenz.y[2]}).to_csv(OUT / 'lorenz.csv', index=False)
pd.DataFrame({'t': t_ccm, 'source': source_series, 'target': target_series}).to_csv(OUT / 'ccm_pair.csv', index=False)
pd.DataFrame({'t': t, 'stock_index': stock_index, 'bond_yield': bond_yield}).to_csv(OUT / 'stock_bond.csv', index=False)
