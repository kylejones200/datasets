"""Synthetic data for "Data sources, cleaning, resampling, and integration for Electric Utility Analytics".

https://medium.com/@kyle-t-jones/data-sources-cleaning-resampling-and-integration-for-electric-utility-analytics-4efb4d20ee01

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: smart_meter_sample.csv, scada_frequency.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import pandas as pd
import numpy as np

def generate_synthetic_scada_data():
    """
    Generate synthetic SCADA-like grid frequency data.
    """
    time = pd.date_range("2022-01-01", periods=1440, freq="min")  # 1 day of minute data
    freq = 60 + np.random.normal(0, 0.02, size=1440)  # Nominal 60 Hz with noise
    return pd.DataFrame({"timestamp": time, "frequency_hz": freq})

smart_meter_data = pd.DataFrame({
    "timestamp": pd.date_range("2022-01-01", periods=96, freq="15min"),
    "consumption_kwh": np.random.uniform(0.2, 1.5, size=96)
})

df_scada = generate_synthetic_scada_data()

# --- save (added) ---
smart_meter_data.to_csv(OUT / 'smart_meter_sample.csv', index=False)
df_scada.to_csv(OUT / 'scada_frequency.csv', index=False)
