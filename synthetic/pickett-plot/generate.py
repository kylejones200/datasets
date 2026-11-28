"""Synthetic data for "Pickett Plot for Formation Evaluation in Python".

https://medium.com/@kyle-t-jones/pickett-plot-for-formation-evaluation-in-python-b315a146f69d

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: pickett_points.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

rw = 0.03    # formation water resistivity (ohm·m)
m = 2.0      # cementation exponent
n = 2.0      # saturation exponent
a = 1.0      # tortuosity

np.random.seed(42)

phi_pay = np.random.uniform(0.12, 0.22, 80)
rt_pay = (a * rw / (phi_pay**m * 0.25**n)) * np.random.lognormal(0, 0.3, 80)
phi_trans = np.random.uniform(0.08, 0.18, 60)
rt_trans = (a * rw / (phi_trans**m * 0.55**n)) * np.random.lognormal(0, 0.25, 60)
phi_water = np.random.uniform(0.05, 0.20, 80)
rt_water = (a * rw / (phi_water**m * 1.0**n)) * np.random.lognormal(0, 0.2, 80)

# --- save (added) ---
import pandas as pd
pd.concat([pd.DataFrame({'zone': 'pay', 'phi': phi_pay, 'rt': rt_pay}),
           pd.DataFrame({'zone': 'transition', 'phi': phi_trans, 'rt': rt_trans}),
           pd.DataFrame({'zone': 'water', 'phi': phi_water, 'rt': rt_water})]).to_csv(OUT / 'pickett_points.csv', index=False)
