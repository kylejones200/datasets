"""Synthetic data for "Data Quality Assessment and Preprocessing for Time Series".

https://medium.com/@kyle-t-jones/data-quality-assessment-and-preprocessing-for-time-series-59af0a237dc7

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: irregular_series_with_issues.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(42)
dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
values = 100 + np.random.normal(0, 10, len(dates))

# Create DataFrame and introduce quality issues
df = pd.DataFrame({'timestamp': dates, 'value': values})
df.loc[10:15, 'value'] = np.nan  # Missing values
df.loc[50, 'value'] = 1000  # Obvious outlier
df = df.sample(frac=0.95)  # Create irregular timestamps

# Sort the dataframe by timestamp to ensure proper plotting
df = df.sort_values('timestamp')

# --- save (added) ---
df.to_csv(OUT / 'irregular_series_with_issues.csv', index=False)
