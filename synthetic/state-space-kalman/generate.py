"""Synthetic data for "State Space Models and Kalman Filtering for Time Series Analysis".

https://medium.com/@kyle-t-jones/state-space-models-and-kalman-filtering-for-time-series-analysis-df404ad4cc2b

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: trajectory.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

def generate_trajectory(n_steps, noise_std=0.1):
    """Generate a noisy trajectory"""
    t = np.linspace(0, 4 * np.pi, n_steps)
    true_position = 10 * np.sin(t)
    true_velocity = 10 * np.cos(t)
    true_states = np.vstack((true_position, true_velocity))
    measurements = true_position + np.random.normal(0, noise_std, n_steps)
    return true_states, measurements

n_steps = 100
true_states, measurements = generate_trajectory(n_steps)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'true_position': true_states[0], 'true_velocity': true_states[1], 'measurement': measurements}).to_csv(OUT / 'trajectory.csv', index_label='step')
