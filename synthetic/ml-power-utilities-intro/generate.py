"""Synthetic data for "Machine Learning in Power and Utilities".

https://medium.com/@kyle-t-jones/machine-learning-in-power-and-utilities-8a5aa9aa3341

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: daily_load.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np
import pandas as pd

def generate_synthetic_load(days=365):
    """
    Generate synthetic daily load data with seasonal and random components.

    Args:
        days (int): Number of days to simulate.

    Returns:
        pd.DataFrame: Date and load values.
    """
    dates = pd.date_range("2022-01-01", periods=days, freq="D")
    base_load = 1000 + 200 * np.sin(2 * np.pi * dates.dayofyear / 365)
    noise = np.random.normal(0, 50, size=days)
    load = base_load + noise
    return pd.DataFrame({"Date": dates, "Load_MW": load})

df_load = generate_synthetic_load()

# --- save (added) ---
df_load.to_csv(OUT / 'daily_load.csv', index=False)
