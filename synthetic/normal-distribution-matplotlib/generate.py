"""Synthetic data for "Visualizing the normal distribution with Python and Matplotlib".

https://medium.com/@kyle-t-jones/visualizing-the-normal-distribution-with-python-and-matplotlib-c501e3c594f8

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: normal_0_1_n1000.csv, normal_50_10_n100000.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

mu, sigma = 0, 1 # mean and standard deviation
s = np.random.normal(mu, sigma, 1000)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'s': s}).to_csv(OUT / 'normal_0_1_n1000.csv', index=False)
mu, sigma = 50, 10  # article's second draw
s2 = np.random.normal(mu, sigma, 100000)
pd.DataFrame({'s': s2}).to_csv(OUT / 'normal_50_10_n100000.csv', index=False)
