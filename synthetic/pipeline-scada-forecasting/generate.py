"""Synthetic data for "Pipeline SCADA Forecasting: Predicting Flow and Pressure with Physics-Informed Machine Learning in…".

https://medium.com/@kyle-t-jones/pipeline-scada-forecasting-predicting-flow-and-pressure-with-physics-informed-machine-learning-in-e15dcf3c7cea

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: pipeline_scada_hourly.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_synthetic_scada_data(hours=672, seed=3363):
    """
    Generate realistic pipeline SCADA telemetry.
    
    Simulates 4 weeks of hourly data with:
    - Diurnal and weekly flow patterns
    - Temperature-dependent gas properties
    - Hydraulic pressure drop relationships
    - Customer nomination influences
    
    Parameters:
    -----------
    hours : int
        Number of hours to simulate (default: 4 weeks)
    seed : int
        Random seed for reproducibility
    
    Returns:
    --------
    pd.DataFrame : SCADA telemetry with timestamp index
    """
    rng = np.random.default_rng(seed)
    
    # Create timestamp index
    time = pd.date_range("2024-01-01", periods=hours, freq="h")
    
    # Ambient temperature (°C) - diurnal cycle + measurement noise
    temp_celsius = (
        15 +                                          # Baseline
        10 * np.sin(2 * np.pi * time.hour / 24) +   # Diurnal variation
        rng.normal(0, 1, hours)                      # Measurement noise
    )
    
    # Customer nominations (MMscf/d) - weekly cycle + variations
    nominations = (
        200 +                                         # Baseline demand
        40 * np.sin(2 * np.pi * np.arange(hours) / (7*24)) + # Weekly pattern
        rng.normal(0, 5, hours)                       # Demand variability
    )
    
    # Pipeline specifications
    diameter_inches = 24
    length_km = 100
    roughness = 0.00015  # Pipe roughness factor
    
    # Flow rate (MMscf/d) - driven by nominations, temperature, and operational patterns
    flow_mmscfd = (
        220 +                                         # Baseline capacity
        0.6 * nominations +                           # Nomination influence
        -0.8 * temp_celsius +                         # Temperature effect on density
        5 * np.sin(2 * np.pi * time.hour / 24) +     # Operational adjustments
        rng.normal(0, 6, hours)                       # Process noise
    )
    flow_mmscfd = np.clip(flow_mmscfd, 120, 350)    # Physical capacity limits
    
    # Pressure drop calculation (simplified Darcy-Weisbach)
    # ΔP ∝ (Q/D²)^1.8 for turbulent gas flow
    k_drop = 0.05  # Pressure drop coefficient (psig per normalized flow)
    pressure_drop = (
        k_drop * (flow_mmscfd / 100) ** 1.8 +        # Hydraulic head loss
        rng.normal(0, 0.8, hours)                     # Measurement noise
    )
    
    # Suction pressure (upstream, psig) - relatively stable with diurnal pattern
    p_suction_psig = (
        650 +                                         # Nominal suction pressure
        10 * np.sin(2 * np.pi * time.hour / 24) +    # Diurnal variation
        rng.normal(0, 1.5, hours)                     # Measurement noise
    )
    
    # Discharge pressure (downstream, psig) - suction minus hydraulic drop
    p_discharge_psig = p_suction_psig - pressure_drop
    
    # Create DataFrame
    scada_data = pd.DataFrame({
        'temp_celsius': temp_celsius,
        'nominations_mmscfd': nominations,
        'flow_mmscfd': flow_mmscfd,
        'p_suction_psig': p_suction_psig,
        'p_discharge_psig': p_discharge_psig
    }, index=time)
    
    return scada_data

scada = generate_synthetic_scada_data(hours=24*28)

# --- save (added) ---
scada.to_csv(OUT / 'pipeline_scada_hourly.csv')
