"""Synthetic data for "Using ML for Surge and Overpressure Surrogate Modeling for Real-Time Pipeline Transient Analysis".

https://medium.com/@kyle-t-jones/using-ml-for-surge-and-overpressure-surrogate-modeling-for-real-time-pipeline-transient-analysis-3ba2419dfd19

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: surge_scenarios_walkthrough.csv, surge_scenarios.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

def generate_surge_scenarios(n_scenarios=5000, seed=2025):
    """
    Generate synthetic transient scenarios with physics-inspired relationships.
    """
    rng = np.random.default_rng(seed)
    
    # Input parameters (varied across scenarios)
    linepack = rng.uniform(0.6, 1.4, n_scenarios)         # Relative to normal (dimensionless)
    closure_time = rng.uniform(0.2, 10.0, n_scenarios)    # Seconds
    pump_trip = rng.integers(0, 2, n_scenarios)           # 0=no, 1=yes
    velocity = rng.uniform(0.5, 3.0, n_scenarios)         # m/s
    elevation_drop = rng.uniform(-80, 120, n_scenarios)   # m (negative = uphill)
    temperature = rng.uniform(0, 35, n_scenarios)         # °C
    
    # Physics-based target: peak overpressure
    # Components:
    # 1. Joukowsky surge (inversely proportional to closure time)
    base_surge = 35 * velocity / (1 + closure_time / 2.0)
    
    # 2. Static head contribution (elevation changes)
    static_head = 0.433 * (elevation_drop / 10.0)  # psi per 10m
    
    # 3. Pump trip amplification
    pump_effect = pump_trip * (12 + 6 * np.tanh(3 * (1.5 - velocity)))
    
    # 4. Linepack (compressibility) effect
    linepack_effect = 8 * (linepack - 1.0)
    
    # 5. Temperature effect (minor, via fluid properties)
    temp_effect = 0.2 * temperature
    
    # 6. Realistic noise
    noise = rng.normal(0, 2.0, n_scenarios)
    
    # Baseline operating pressure + surge components
    peak_overpress = (
        200 +  # Baseline operating pressure (psig)
        base_surge +
        static_head +
        pump_effect +
        linepack_effect +
        temp_effect +
        noise
    )
    
    df = pd.DataFrame({
        'linepack': linepack,
        'closure_time_s': closure_time,
        'pump_trip': pump_trip,
        'velocity_ms': velocity,
        'elevation_drop_m': elevation_drop,
        'temperature_c': temperature,
        'peak_overpress_psig': peak_overpress
    })
    
    return df

df_train = generate_surge_scenarios(n_scenarios=5000)

def generate_surge_scenarios(n=5000, seed=42):
    rng = np.random.default_rng(seed)
    
    linepack = rng.uniform(0.6, 1.4, n)
    closure_time = rng.uniform(0.2, 10.0, n)
    pump_trip = rng.integers(0, 2, n)
    velocity = rng.uniform(0.5, 3.0, n)
    elev = rng.uniform(-80, 120, n)
    temp = rng.uniform(0, 35, n)
    
    base = 35 * velocity / (1 + closure_time / 2.0)
    head = 0.433 * (elev / 10.0)
    trip = pump_trip * (12 + 6 * np.tanh(3 * (1.5 - velocity)))
    pack = 8 * (linepack - 1.0)
    noise = rng.normal(0, 2.0, n)
    
    peak = 200 + base + head + trip + pack + 0.2 * temp + noise
    
    return pd.DataFrame({
        'linepack': linepack,
        'closure_time_s': closure_time,
        'pump_trip': pump_trip,
        'velocity_ms': velocity,
        'elevation_drop_m': elev,
        'temperature_c': temp,
        'peak_overpress_psig': peak
    })

df = generate_surge_scenarios(5000)

# --- save (added) ---
df_train.to_csv(OUT / 'surge_scenarios_walkthrough.csv', index=False)  # walkthrough function, seed 2025
df.to_csv(OUT / 'surge_scenarios.csv', index=False)  # complete script, seed 42
