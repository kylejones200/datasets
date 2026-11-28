"""Synthetic data for "Time Series Analysis with Hugging Face".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: two_class_series.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
n_samples = 100
n_timestamps = 50
# Create time series with two classes
class_0 = np.random.normal(0, 1, (n_samples // 2, n_timestamps))
class_1 = np.random.normal(2, 1, (n_samples // 2, n_timestamps))
# Combine data and labels
X = np.vstack((class_0, class_1))
y = np.array([0] * (n_samples // 2) + [1] * (n_samples // 2))
# Convert to DataFrame
df = pd.DataFrame(X)
df['label'] = y

# --- save (added) ---
df.to_csv(OUT / 'two_class_series.csv', index=False)
