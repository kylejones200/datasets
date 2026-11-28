"""Synthetic data for "Boosting, Stacking, and Bagging for Ensemble Models for Time Series Analysis with Python".

https://medium.com/@kyle-t-jones/boosting-stacking-and-bagging-for-ensemble-models-for-time-series-analysis-with-python-d74ab9026782

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: random_walk.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

np.random.seed(42)
data = np.cumsum(np.random.randn(365))  # Cumulative sum to mimic trend

# --- save (added) ---
import pandas as pd
pd.DataFrame({'value': data}).to_csv(OUT / 'random_walk.csv', index_label='t')
