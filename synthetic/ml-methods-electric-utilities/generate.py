"""Synthetic data for "Machine Learning Methods for to Electric Utilities (Regression, classification, and clustering)".

https://medium.com/@kyle-t-jones/machine-learning-methods-for-to-electric-utilities-regression-classification-and-clustering-cf6ed4275f5e

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: regression_temperature_load.csv, classification_equipment_failure.csv, clustering_load_profiles.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np
import pandas as pd

def generate_regression_data(samples=200):
    """
    Generate synthetic regression data: temperature vs. daily load (MW).
    """
    temp = np.random.normal(20, 8, samples)  # Ambient temperature (C)
    load = 900 + 15 * temp + np.random.normal(0, 30, samples)  # Linear relationship
    return pd.DataFrame({"Temperature_C": temp, "Load_MW": load})

def generate_classification_data(samples=200):
    """
    Generate synthetic classification data: equipment age, load -> failure probability.
    """
    age = np.random.uniform(1, 30, samples)  # Equipment age (years)
    load = np.random.uniform(500, 1000, samples)  # Transformer load (kVA)
    failure_prob = 1 / (1 + np.exp(-(0.1 * age + 0.002 * load - 7)))  # Sigmoid risk
    failure = np.random.binomial(1, failure_prob)
    return pd.DataFrame({"Age_Years": age, "Load_kVA": load, "Failure": failure})

df_reg = generate_regression_data()

df_class = generate_classification_data()
retries = 0
while df_class["Failure"].nunique() < 2 and retries < 5:
    df_class = generate_classification_data()
    retries += 1

np.random.seed(42)
cluster1 = np.random.normal(15, 2, (50, 24))  # Low consumption
cluster2 = np.random.normal(25, 3, (50, 24))  # Medium consumption
cluster3 = np.random.normal(40, 4, (50, 24))  # High consumption
data = np.vstack([cluster1, cluster2, cluster3])

# --- save (added) ---
df_reg.to_csv(OUT / 'regression_temperature_load.csv', index=False)
df_class.to_csv(OUT / 'classification_equipment_failure.csv', index=False)
pd.DataFrame(data, columns=[f'h{h:02d}' for h in range(24)]).to_csv(OUT / 'clustering_load_profiles.csv', index=False)
