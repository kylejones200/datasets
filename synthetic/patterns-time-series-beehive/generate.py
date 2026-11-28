"""Synthetic data for "Patterns in Time Series for Forecasting".

https://medium.com/@kyle-t-jones/patterns-in-time-series-for-forecasting-8a0d3ad3b7f5

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Only change: pandas 3 frequency aliases ('H' to 'h'), same dates. Run: python generate.py
Writes: beehive.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import pandas as pd
import numpy as np

date_range = pd.date_range(start="2024-01-01", periods=48, freq="h")
data = {'temperature': np.random.normal(35, 2, len(date_range)),
        'weight': 50 + np.cumsum(np.random.normal(0.2, 0.1, len(date_range))),
        'bee_traffic': np.sin(np.linspace(0, 3*np.pi, len(date_range))) * 50 + 200}
df = pd.DataFrame(data, index=date_range)
df.index.name = 'time'

# --- save (added) ---
df.to_csv(OUT / 'beehive.csv')
