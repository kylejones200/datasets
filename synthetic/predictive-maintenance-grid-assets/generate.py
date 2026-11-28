"""Synthetic data for "Predictive Maintenance for Grid Assets: Condition-based maintenance with classification and anomaly…".

https://medium.com/@kyle-t-jones/predictive-maintenance-for-grid-assets-condition-based-maintenance-with-classification-and-anomaly-689ab3490a11

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: transformer_scada.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

def generate_synthetic_scada_data(samples=2000):
    """
    Generate synthetic SCADA data for transformer monitoring.
    Features: temperature, vibration, oil pressure, load.
    """
    np.random.seed(42)
    temp = np.random.normal(60, 5, samples)
    vibration = np.random.normal(0.2, 0.05, samples)
    oil_pressure = np.random.normal(25, 3, samples)
    load = np.random.normal(800, 100, samples)

    # Simulate failures: elevated temp/vibration correlated with failures
    failure_prob = 1 / (1 + np.exp(-(0.05*(temp-65) + 8*(vibration-0.25))))
    failures = np.random.binomial(1, failure_prob)

    return pd.DataFrame({
        "Temperature_C": temp,
        "Vibration_g": vibration,
        "OilPressure_psi": oil_pressure,
        "Load_kVA": load,
        "Failure": failures
    })

# --- save (added) ---
df = generate_synthetic_scada_data()  # as in the article's __main__
df.to_csv(OUT / 'transformer_scada.csv', index=False)
