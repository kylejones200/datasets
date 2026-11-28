"""Synthetic data for "Alternative Predictive Maintenance Performance Metrics using Cohen’s Kappa, Wilcoxon T, and…".

https://medium.com/@kyle-t-jones/alternative-predictive-maintenance-performance-metrics-using-cohens-kappa-wilcoxon-t-and-99a2a886ad5f

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: health_states_models.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

np.random.seed(42)
n = 200
states = [1]
for _ in range(n - 1):
    move = np.random.choice([-1, 0, 1], p=[0.1, 0.8, 0.1])
    states.append(np.clip(states[-1] + move, 0, 2))

# --- Model behavior ---
def simulate_model(true_states, direction):
    shift = lambda x: np.clip(x + np.random.choice([0, direction], p=[0.8, 0.2]), 0, 2)
    return list(map(shift, true_states))

df = pd.DataFrame({
    'True': states,
    'Model_A': simulate_model(states, direction=-1),  # Conservative
    'Model_B': simulate_model(states, direction=1)    # Aggressive
})

# --- save (added) ---
df.to_csv(OUT / 'health_states_models.csv', index_label='t')
