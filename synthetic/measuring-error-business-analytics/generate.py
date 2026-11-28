"""Synthetic data for "Why Measuring Error Matters in Business Analytics and How to Do It".

https://medium.com/@kyle-t-jones/why-measuring-error-matters-in-business-analytics-and-how-to-do-it-2ef47d2d5dc1

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: regression_example.csv, classification_example.csv, kpi_control_chart.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd
np.random.seed(42)
kpi = pd.Series(np.random.normal(loc=100, scale=3, size=100))

# --- save (added) ---
pd.DataFrame({'y_true': [100, 200, 300], 'y_pred': [110, 190, 310]}).to_csv(OUT / 'regression_example.csv', index=False)  # article's inline values
pd.DataFrame({'y_true': [1, 0, 1, 1, 0], 'y_pred': [1, 0, 0, 1, 0], 'y_prob': [0.9, 0.2, 0.3, 0.8, 0.1]}).to_csv(OUT / 'classification_example.csv', index=False)  # article's inline values
kpi.to_csv(OUT / 'kpi_control_chart.csv', index_label='t', header=['kpi'])
