"""Synthetic data for "Histograms in Econometric Analysis".

https://medium.com/@kyle-t-jones/histograms-in-econometric-analysis-3c352e011f4e

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: incomes.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

np.random.seed(42)
income_before = np.random.normal(50000, 15000, 1000)
income_after = np.random.normal(47000, 13000, 1000)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'income_before': income_before, 'income_after': income_after}).to_csv(OUT / 'incomes.csv', index=False)
