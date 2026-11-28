"""Synthetic data for "Martingales in Quantitative Finance".

https://medium.com/@kyle-t-jones/martingales-in-quantitative-finance-2edba81c22a5

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: binomial_path.csv, exponential_martingale.csv, girsanov.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

def simulate_binomial_tree(S0, u, d, r, steps):
    q = (1 + r - d) / (u - d)
    paths = [S0]
    for _ in range(steps):
        move = np.random.choice([u, d], p=[q, 1 - q])
        paths.append(paths[-1] * move)
    return paths

# Brownian Motion and exponential martingale
def simulate_exponential_martingale(theta, T, steps):
    dt = T / steps
    W = np.cumsum(np.random.normal(0, np.sqrt(dt), size=steps))
    W = np.insert(W, 0, 0)
    t = np.linspace(0, T, steps + 1)
    Z = np.exp(-theta * W - 0.5 * theta**2 * t)
    return t, W, Z

# Girsanov: original and shifted Brownian motion
def simulate_girsanov(theta, T, steps):
    dt = T / steps
    W = np.cumsum(np.random.normal(0, np.sqrt(dt), size=steps))
    W = np.insert(W, 0, 0)
    t = np.linspace(0, T, steps + 1)
    W_tilde = W + theta * t
    return t, W, W_tilde

binomial_path = simulate_binomial_tree(S0=100, u=1.1, d=0.9, r=0.05, steps=50)

t, W, Z = simulate_exponential_martingale(theta=0.7, T=1, steps=1000)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'step': range(len(binomial_path)), 'S': binomial_path}).to_csv(OUT / 'binomial_path.csv', index=False)
pd.DataFrame({'t': t, 'W': W, 'Z': Z}).to_csv(OUT / 'exponential_martingale.csv', index=False)
t, W, W_tilde = simulate_girsanov(theta=0.7, T=1, steps=1000)  # article line, after the martingale is saved
pd.DataFrame({'t': t, 'W': W, 'W_tilde': W_tilde}).to_csv(OUT / 'girsanov.csv', index=False)
