"""Synthetic data for "Locational Marginal Pricing for Arbitrage in Power Markets".

https://medium.com/@kyle-t-jones/locational-marginal-pricing-for-arbitrage-in-power-markets-54628ab01a4f

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article stamps rows with datetime.now(); this file fixes that at 2026-11-27 so the output does not change from day to day. Run: python generate.py
Writes: node_lmp_24h.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
from datetime import datetime, timedelta

def generate_multi_node_lmp(hours=24, seed=42):
    """
    Generate realistic LMP data for multiple market nodes.
    
    Captures hub pricing, constrained zones, renewable zones,
    and urban load centers with realistic price relationships.
    """
    np.random.seed(seed)
    
    node_data = []
    base_time = datetime(2026, 11, 27).replace(hour=0, minute=0, second=0, microsecond=0)
    
    for hour in range(hours):
        timestamp = base_time + timedelta(hours=hour)
        
        # Hub price (baseline reference)
        hub_price = 82.44 + np.random.randn() * 8
        
        # Constrained zone (typically higher due to congestion)
        constraint_premium = 15 + np.random.randn() * 12
        if 16 <= hour <= 21:  # Peak hours see more congestion
            constraint_premium *= 1.5
        constrained_price = hub_price + constraint_premium
        
        # Renewable zone (typically lower due to cheap generation)
        renewable_discount = -8 + np.random.randn() * 6
        renewable_price = hub_price + renewable_discount
        
        # Urban load center (higher due to local demand)
        urban_premium = 8 + np.random.randn() * 10
        if 17 <= hour <= 20:  # Evening peak in cities
            urban_premium *= 1.3
        urban_price = hub_price + urban_premium
        
        node_data.append({
            'timestamp': timestamp,
            'hour': hour,
            'hub_price': hub_price,
            'constrained_zone': constrained_price,
            'renewable_zone': renewable_price,
            'urban_center': urban_price
        })
    
    return node_data

node_prices = generate_multi_node_lmp()

# --- save (added) ---
import pandas as pd
pd.DataFrame(node_prices).to_csv(OUT / 'node_lmp_24h.csv', index=False)
