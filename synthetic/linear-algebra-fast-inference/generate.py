"""Synthetic data for "Linear Algebra for Fast Inference: Converting Models to Matrix Operations".

https://medium.com/@kyle-t-jones/linear-algebra-for-fast-inference-converting-models-to-matrix-operations-9c2be3979711

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: logistic_train.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

X_train = np.random.randn(100, 3)
y_train = (X_train @ np.array([0.5, -1.2, 2.0]) + 0.3 > 0).astype(int)

# --- save (added) ---
import pandas as pd
df = pd.DataFrame(X_train, columns=['x1', 'x2', 'x3']); df['y'] = y_train
df.to_csv(OUT / 'logistic_train.csv', index=False)
