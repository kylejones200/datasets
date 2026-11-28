"""Synthetic data for "Customer Analytics and Demand Response: AMI-driven segmentation and targeting for effective demand…".

https://medium.com/@kyle-t-jones/customer-analytics-and-demand-response-ami-driven-segmentation-and-targeting-for-effective-demand-540059580b23

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Only change: pandas 3 frequency aliases ('H' to 'h'), same dates. Run: python generate.py
Writes: smart_meter_hourly.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np
import pandas as pd

def generate_smart_meter_data(customers=200, days=14):
    """
    Generate synthetic smart meter data (hourly kWh for multiple customers).
    """
    rng = pd.date_range("2022-01-01", periods=24 * days, freq="h")
    profiles = []
    for _ in range(customers):
        base = np.random.uniform(0.3, 1.0)  # Base consumption
        morning_peak = base + 0.5 * np.exp(-0.5 * (np.arange(24) - 7) ** 2)
        evening_peak = base + 0.8 * np.exp(-0.5 * (np.arange(24) - 19) ** 2)
        daily_profile = (morning_peak + evening_peak) / 2
        load = np.tile(daily_profile, days) + np.random.normal(0, 0.05, 24 * days)
        profiles.append(load)
    df = pd.DataFrame(profiles, columns=rng)
    return df

df_smart = generate_smart_meter_data()

# --- save (added) ---
df_smart.T.to_csv(OUT / 'smart_meter_hourly.csv', index_label='timestamp')  # one column per customer
