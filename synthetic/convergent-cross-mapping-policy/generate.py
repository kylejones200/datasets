"""Synthetic data for "Convergent Cross Mapping for Causal Inference in Public Policy".

https://medium.com/@kyle-t-jones/convergent-cross-mapping-for-causal-inference-in-public-policy-f4ab090cbe6f

Reproduces the article's own data-generation code, copied verbatim from the
published article. Run: python generate.py
Writes: subsidies_prices.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)
subsidies = np.cumsum(np.random.randn(200))  # Simulated subsidy data
prices = np.cumsum(np.random.randn(200))  # Simulated electricity price data

# --- save (added) ---
import pandas as pd
pd.DataFrame({'subsidies': subsidies, 'prices': prices}).to_csv(OUT / 'subsidies_prices.csv', index_label='t')
