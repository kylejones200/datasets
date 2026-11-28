"""Synthetic data for "Preventing Catastrophic Losses in Real-Time Risk Management for Power Portfolios".

https://medium.com/@kyle-t-jones/preventing-catastrophic-losses-in-real-time-risk-management-for-power-portfolios-29d634748882

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: price_history.csv, positions.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

positions = [
    {'asset': 'power_spot', 'quantity': 500, 'current_price': 85.00},      # 500 MW power
    {'asset': 'gas_futures', 'quantity': -200, 'current_price': 4.50},     # Short 200 MMBtu gas
    {'asset': 'coal_forward', 'quantity': 1000, 'current_price': 75.00}    # Long coal
]

np.random.seed(42)
price_data = {
    'power_spot': 85 + np.cumsum(np.random.randn(252) * 5),
    'gas_futures': 4.5 + np.cumsum(np.random.randn(252) * 0.3),
    'coal_forward': 75 + np.cumsum(np.random.randn(252) * 3)
}

# --- save (added) ---
import pandas as pd
pd.DataFrame(price_data).to_csv(OUT / 'price_history.csv', index_label='day')
pd.DataFrame(positions).to_csv(OUT / 'positions.csv', index=False)  # article's inline positions
