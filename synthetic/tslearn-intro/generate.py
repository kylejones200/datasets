"""Synthetic data for "tslearn for Time Series Analysis with Python".

https://medium.com/@kyle-t-jones/tslearn-for-time-series-analysis-with-python-237b5139c67e

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Two names are added to keep the first draw before the article reuses X. Run: python generate.py
Writes: classification_200x50.csv, clustering_100x50.csv, cross_validation_200x50.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

X = np.random.rand(200, 50, 1)
y = np.random.randint(0, 2, size=200)
X_train_all, y_train_all = X, y

X = np.random.rand(100, 50, 1)

# --- save (added) ---
import pandas as pd
cols = [f't{i:02d}' for i in range(50)]
df = pd.DataFrame(X_train_all.reshape(200, 50), columns=cols); df.insert(0, 'y', y_train_all)
df.to_csv(OUT / 'classification_200x50.csv', index=False)
pd.DataFrame(X.reshape(100, 50), columns=cols).to_csv(OUT / 'clustering_100x50.csv', index=False)
X3 = np.random.rand(200, 50, 1); y3 = np.random.randint(0, 2, size=200)  # article's cross-validation draw
df3 = pd.DataFrame(X3.reshape(200, 50), columns=cols); df3.insert(0, 'y', y3)
df3.to_csv(OUT / 'cross_validation_200x50.csv', index=False)
