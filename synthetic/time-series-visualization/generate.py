"""Synthetic data for "Time Series Visualization with Matplotlib and Plotly".

https://medium.com/@kyle-t-jones/time-series-visualization-with-matplotlib-and-plotly-be27b73cf881

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: daily_values.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(42)
time = pd.date_range(start="2023-01-01", periods=100, freq="D")
data = {
    "Date": time,
    "Value": 100 + 2 * np.arange(100) + np.sin(np.linspace(0, 10, 100)) * 10 + np.random.normal(0, 5, 100),
}
df = pd.DataFrame(data)

df["Value_2"] = df["Value"] + np.random.normal(0, 10, len(df))

# --- save (added) ---
df.to_csv(OUT / 'daily_values.csv', index=False)
