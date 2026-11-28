"""Synthetic data for "Transition Densities and Partial Differential Equations in Quantitative Finance".

https://medium.com/@kyle-t-jones/transition-densities-and-partial-differential-equations-in-quantitative-finance-eceae7d8beb3

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: trinomial_path.csv, fokker_planck_density.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

def trinomial_step(S, u, d, m, pu, pd, pm):
    outcome = np.random.choice([u, m, d], p=[pu, pm, pd])
    return S * outcome

def fokker_planck_evolution(mu, sigma, x, t, dx, dt, steps):
    p = np.exp(-x**2)  # Initial guess
    p /= np.sum(p) * dx
    for _ in range(steps):
        dpdx = np.gradient(p, dx)
        d2pdx2 = np.gradient(dpdx, dx)
        drift_term = -mu * dpdx
        diffusion_term = 0.5 * sigma**2 * d2pdx2
        p += dt * (drift_term + diffusion_term)
        p = np.maximum(p, 0)
        p /= np.sum(p) * dx  # Renormalize
    return p

S = 100
u, d, m = 1.1, 0.9, 1.0
pu, pd, pm = 0.3, 0.3, 0.4
steps = 100
prices = [S]
for _ in range(steps):
    S = trinomial_step(S, u, d, m, pu, pd, pm)
    prices.append(S)

x = np.linspace(-5, 5, 500)
dx = x[1] - x[0]
dt = 0.001
p = fokker_planck_evolution(mu=0.0, sigma=1.0, x=x, t=0, dx=dx, dt=dt, steps=100)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'step': range(len(prices)), 'price': prices}).to_csv(OUT / 'trinomial_path.csv', index=False)
pd.DataFrame({'x': x, 'p': p}).to_csv(OUT / 'fokker_planck_density.csv', index=False)
