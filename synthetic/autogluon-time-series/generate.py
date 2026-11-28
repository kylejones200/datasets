"""Synthetic data for "AutoGluon for Time Series Forecasting in Python".

https://medium.com/@kyle-t-jones/autogluon-for-time-series-forecasting-in-python-1db0f24faa6c

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: seasonal_sales_three_items.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(42)  # for reproducibility

# Generate timestamps for 3 years of monthly data
timestamps = pd.date_range("2020-01-01", periods=36, freq="ME")

# Function to create seasonal pattern
def create_seasonal_data(base_value, trend, seasonal_amplitude, noise_level):
    time = np.arange(len(timestamps))
    # Trend component
    trend_component = base_value + trend * time
    # Seasonal component (yearly seasonality)
    seasonal_component = seasonal_amplitude * np.sin(2 * np.pi * time / 12)
    # Random noise
    noise = np.random.normal(0, noise_level, len(time))
    return trend_component + seasonal_component + noise

# Create different patterns for different items
data = {
    "item_id": ["A"] * 36 + ["B"] * 36 + ["C"] * 36,
    "timestamp": timestamps.tolist() * 3,
    "sales": np.concatenate([
        # Item A: Strong seasonality, moderate trend, low noise
        create_seasonal_data(base_value=1000, trend=15, seasonal_amplitude=200, noise_level=30),
        # Item B: Moderate seasonality, high trend, moderate noise
        create_seasonal_data(base_value=500, trend=25, seasonal_amplitude=100, noise_level=50),
        # Item C: Weak seasonality, negative trend, high noise
        create_seasonal_data(base_value=1500, trend=-10, seasonal_amplitude=50, noise_level=100)
    ])
}

# Create DataFrame and set multi-index
df = pd.DataFrame(data)

# --- save (added) ---
df.to_csv(OUT / 'seasonal_sales_three_items.csv', index=False)
