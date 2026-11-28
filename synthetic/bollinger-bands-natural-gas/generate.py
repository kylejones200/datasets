"""Synthetic data for "Bollinger Bands for time series analysis using Natural Gas Prices with Python".

https://medium.com/@kyle-t-jones/bollinger-bands-for-time-series-analysis-using-natural-gas-prices-with-python-f0d13181b26f

Reproduces the article's own data-generation code, copied verbatim from the
published article. Run: python generate.py
Writes: prices.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(42)

def generate_synthetic_price_data(n_days=365):
    """Generate synthetic stock price data with realistic characteristics."""
    dates = pd.date_range(start='2023-01-01', periods=n_days, freq='D')
    
    # Start price and parameters
    base_price = 100
    drift = 0.0005
    volatility = 0.02
    
    # Generate log returns
    returns = np.random.normal(drift, volatility, n_days)
    
    # Convert to price series
    prices = base_price * np.exp(np.cumsum(returns))
    
    df = pd.DataFrame({
        'date': dates,
        'price': prices
    })
    
    return df

df = generate_synthetic_price_data(n_days=365)

# --- save (added) ---
df.to_csv(OUT / 'prices.csv', index=False)
