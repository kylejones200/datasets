"""Synthetic data for "Neural Networks for Time Series with Tensorflow Keras in Python".

https://medium.com/@kyle-t-jones/neural-networks-for-time-series-with-tensorflow-keras-in-python-0479918268f1

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: trend_sine.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
time = np.arange(100)
data = 10 + 0.5 * time + np.sin(0.2 * time) + np.random.normal(scale=1.0, size=100)

# --- save (added) ---
pd.DataFrame({'time': time, 'value': data}).to_csv(OUT / 'trend_sine.csv', index=False)
