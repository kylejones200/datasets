"""Synthetic data for "Getting Started with Itô’s Lemma for Stochastic Finance".

https://medium.com/@kyle-t-jones/getting-started-with-it%C3%B4s-lemma-for-stochastic-finance-6f2bd5202565

Reproduces the article's own data-generation code, copied verbatim from the
published article. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: gbm.csv, ou.csv, standard_normals.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

def ito_log_gbm(S0, mu, sigma, T, steps):
    dt = T / steps
    t = np.linspace(0, T, steps + 1)
    W = np.cumsum(np.random.normal(0, np.sqrt(dt), size=steps))
    W = np.insert(W, 0, 0)
    ln_S = np.log(S0) + (mu - 0.5 * sigma**2) * t + sigma * W
    S = np.exp(ln_S)
    return t, S, ln_S

# Simulate Ornstein-Uhlenbeck process
def simulate_ou(r0, mu, theta, sigma, T, steps):
    dt = T / steps
    r = np.zeros(steps + 1)
    r[0] = r0
    for i in range(steps):
        dr = theta * (mu - r[i]) * dt + sigma * np.sqrt(dt) * np.random.normal()
        r[i+1] = r[i] + dr
    return np.linspace(0, T, steps + 1), r

# Generate standard normal from Brownian increment
def simulate_standard_normal_from_bm(T, steps):
    dt = T / steps
    dW = np.random.normal(0, np.sqrt(dt), size=steps)
    Z = dW / np.sqrt(dt)  # Standardized to N(0,1)
    return Z

t, S, ln_S = ito_log_gbm(S0=100, mu=0.05, sigma=0.2, T=1, steps=1000)

t_ou, r = simulate_ou(r0=0.03, mu=0.05, theta=0.7, sigma=0.02, T=5, steps=1000)

Z = simulate_standard_normal_from_bm(T=1, steps=10000)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'t': t, 'S': S, 'ln_S': ln_S}).to_csv(OUT / 'gbm.csv', index=False)
pd.DataFrame({'t': t_ou, 'r': r}).to_csv(OUT / 'ou.csv', index=False)
pd.DataFrame({'Z': Z}).to_csv(OUT / 'standard_normals.csv', index=False)
