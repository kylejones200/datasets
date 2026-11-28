"""Synthetic data for "Time Series Classification in Financial Markets with Python".

https://medium.com/@kyle-t-jones/time-series-classification-in-financial-markets-with-python-409e0ff825bb

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: synthetic_ohlcv.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

RNG = np.random.default_rng(7)

n = 3000
ix = pd.date_range('2012-01-02', periods=n, freq='B')
regime = (RNG.random(n) > 0.98).cumsum()
mu = np.where(regime % 2 == 0, 0.02, -0.02)
ret = 0.05 * mu + 0.8 * (RNG.normal(0, 1, n) / 100)
price = 100 + np.cumsum(ret)
open_ = price + RNG.normal(0, 0.1, n)
high = np.maximum(open_, price) + np.abs(RNG.normal(0, 0.2, n))
low = np.minimum(open_, price) - np.abs(RNG.normal(0, 0.2, n))
close = price + RNG.normal(0, 0.1, n)
vol = np.exp(RNG.normal(12, 0.2, n)).astype(int)
df = pd.DataFrame({'open':open_, 'high':high, 'low':low, 'close':close, 'volume':vol, 'regime':regime}, index=ix)

# --- save (added) ---
df.to_csv(OUT / 'synthetic_ohlcv.csv', index_label='date')
