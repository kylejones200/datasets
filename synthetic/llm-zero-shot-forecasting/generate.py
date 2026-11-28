"""Synthetic data for "Large Language Models (LLMs) as Zero-Shot Forecasters for Time Series".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: trend_series.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(42)
time = pd.date_range(start="2023-01-01", periods=50, freq="D")
values = 100 + 2 * np.arange(50) + np.random.normal(0, 5, 50)
# Create a DataFrame
data = pd.DataFrame({"date": time, "value": values})

# --- save (added) ---
data.to_csv(OUT / 'trend_series.csv', index=False)
