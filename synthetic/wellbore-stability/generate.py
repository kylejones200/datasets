"""Synthetic data for "Wellbore Stability Analysis with Python".

https://medium.com/@kyle-t-jones/wellbore-stability-analysis-with-python-819e8f79dea5

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: density_log.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

depth = np.linspace(2600, 3400, 400)
rhob = 2.44 + 0.13 * np.sin(depth / 175) + np.random.normal(0, 0.035, len(depth))
rhob = np.clip(rhob, 2.1, 2.75)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'depth_m': depth, 'rhob_gcc': rhob}).to_csv(OUT / 'density_log.csv', index=False)
