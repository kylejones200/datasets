"""Synthetic data for "Maximum Likelihood Imputation for Missing Time Series in Agricultural Economics".

https://medium.com/@kyle-t-jones/maximum-likelihood-imputation-for-missing-time-series-in-agricultural-economics-bca8cf727185

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: yields.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)

# Simulate 20 years of wheat yield data with a trend and noise
years = np.arange(2000, 2020)
true_yields = 3 + 0.05 * (years - 2000) + np.random.normal(0, 0.2, len(years))
# Introduce missing values at 5 random locations
yields_with_missing = true_yields.copy()
missing_idx = np.random.choice(len(years), size=5, replace=False)
yields_with_missing[missing_idx] = np.nan
# Store in DataFrame

data = pd.DataFrame({
    'Year': pd.to_datetime(years, format='%Y'),
    'Yield': yields_with_missing
})

# --- save (added) ---
data['True_Yield'] = true_yields
data.to_csv(OUT / 'yields.csv', index=False)
