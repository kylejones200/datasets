"""Synthetic data for "Microeconometrics for modeling individual level actions".

https://medium.com/@kyle-t-jones/microeconometrics-for-modeling-individual-level-actions-fa5905da7137

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: ols.csv, panel.csv, iv.csv, logit.csv, tobit.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd

data = {
    "education": [10, 12, 14, 16, 18],
    "wages": [20, 25, 30, 35, 40]
}

df_ols = pd.DataFrame(data)  # (added)

data = {
    "entity": ["A", "A", "B", "B", "C", "C"],
    "time": [1, 2, 1, 2, 1, 2],
    "income": [50, 55, 60, 62, 45, 48],
    "education": [10, 11, 12, 13, 9, 10]
}

df_panel = pd.DataFrame(data)  # (added)

data = {
    "education": [10, 12, 14, 16, 18],
    "ability": [1, 2, 3, 4, 5],  # Endogenous variable
    "instrument": [2, 3, 4, 5, 6],  # Instrument
    "wages": [20, 25, 30, 35, 40]
}

df_iv = pd.DataFrame(data)  # (added)

data = {
    "price": [1, 2, 3, 4, 5],
    "quality": [5, 4, 3, 2, 1],
    "purchase": [1, 1, 0, 0, 0]  # Binary outcome
}

df_logit = pd.DataFrame(data)  # (added)

data = {
    "income": [0, 0, 10, 15, 20],
    "education": [8, 9, 10, 11, 12]
}

df_tobit = pd.DataFrame(data)  # (added)

# --- save (added) ---
for name, d in [('ols', df_ols), ('panel', df_panel), ('iv', df_iv), ('logit', df_logit), ('tobit', df_tobit)]:
    d.to_csv(OUT / f'{name}.csv', index=False)
