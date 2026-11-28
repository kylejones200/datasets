"""Synthetic data for "Model Residuals in Time Series Analysis".

https://medium.com/@kyle-t-jones/model-residuals-in-time-series-analysis-66ad7aed30f9

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: actual_predicted.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
actual_values = np.random.normal(loc=50, scale=10, size=100)
predicted_values = actual_values + np.random.normal(loc=0, scale=5, size=100)

# --- save (added) ---
pd.DataFrame({'actual': actual_values, 'predicted': predicted_values}).to_csv(OUT / 'actual_predicted.csv', index_label='t')
