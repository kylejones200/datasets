"""Synthetic data for "Below is a Python script to test all the models from the chapters you’ve explored (e.g.,".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: random_walk_daily.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
n = 500
time_index = pd.date_range(start="2020-01-01", periods=n, freq="D")
values = 100 + np.cumsum(np.random.normal(0, 1, n))
data = pd.DataFrame({"date": time_index, "value": values})

# --- save (added) ---
data.to_csv(OUT / 'random_walk_daily.csv', index=False)
