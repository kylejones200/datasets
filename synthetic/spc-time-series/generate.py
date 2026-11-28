"""Synthetic data for "Statistical Process Control (SPC) with Time Series Analytics".

https://medium.com/@kyle-t-jones/statistical-process-control-spc-with-time-series-analytics-a65b06661dc2

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: process_values.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
time = pd.date_range(start="2023-01-01", periods=100, freq="D")
values = np.random.normal(50, 2, 100)
# Introduce out-of-control points
values[30:35] += 8
values[70:75] -= 8
# Create a DataFrame
df = pd.DataFrame({"Time": time, "Value": values})

# --- save (added) ---
df.to_csv(OUT / 'process_values.csv', index=False)
