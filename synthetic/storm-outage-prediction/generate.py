"""Synthetic data for "Outage Prediction and Reliability Analytics: Storm-driven outage risk prediction and long-term…".

https://medium.com/@kyle-t-jones/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term-7b98623dbee8

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: storm_outages.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

def generate_storm_outage_data(samples=1500):
    """
    Simulate weather events and outages for overhead distribution lines.
    Features: wind speed, rainfall, tree density, asset age.
    """
    np.random.seed(42)
    wind_speed = np.random.normal(20, 8, samples)   # m/s
    rainfall = np.random.normal(50, 20, samples)    # mm
    tree_density = np.random.uniform(0, 1, samples) # fraction canopy
    asset_age = np.random.uniform(1, 40, samples)   # years

    outage_prob = 1 / (1 + np.exp(-(0.15*(wind_speed-25) + 0.03*(rainfall-60) + 2*(tree_density-0.5))))
    outages = np.random.binomial(1, outage_prob)

    return pd.DataFrame({
        "WindSpeed_mps": wind_speed,
        "Rainfall_mm": rainfall,
        "TreeDensity": tree_density,
        "AssetAge_years": asset_age,
        "Outage": outages
    })

df_outage = generate_storm_outage_data()

# --- save (added) ---
df_outage.to_csv(OUT / 'storm_outages.csv', index=False)
