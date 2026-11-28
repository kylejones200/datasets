"""Synthetic data for "Power Generation Dispatch Optimization: Balancing Profit, Reliability, and Sustainability".

https://medium.com/@kyle-t-jones/power-generation-dispatch-optimization-balancing-profit-reliability-and-sustainability-c3d47668a4c2

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: generation_sources.csv, demand_profile.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np

def define_generation_sources():
    """
    Define characteristics of different generation sources.
    
    Each source has unique cost structures, capabilities, and constraints
    that determine optimal dispatch decisions.
    """
    sources = {
        'coal': {
            'capacity_mw': 800,
            'min_output_mw': 400,  # Must run at least 50% when online
            'variable_cost_mwh': 35.00,  # Fuel + O&M
            'startup_cost': 25000,
            'shutdown_cost': 5000,
            'ramp_rate_mw_hour': 100,  # Slow ramping
            'emissions_co2_ton_mwh': 0.95,
            'min_up_time_hours': 8,  # Can't cycle quickly
            'min_down_time_hours': 4
        },
        'natural_gas_combined_cycle': {
            'capacity_mw': 600,
            'min_output_mw': 200,
            'variable_cost_mwh': 45.00,
            'startup_cost': 8000,
            'shutdown_cost': 1000,
            'ramp_rate_mw_hour': 200,  # Faster ramping
            'emissions_co2_ton_mwh': 0.55,
            'min_up_time_hours': 2,
            'min_down_time_hours': 1
        },
        'natural_gas_peaker': {
            'capacity_mw': 250,
            'min_output_mw': 50,
            'variable_cost_mwh': 85.00,  # Expensive but flexible
            'startup_cost': 1500,
            'shutdown_cost': 500,
            'ramp_rate_mw_hour': 250,  # Very fast
            'emissions_co2_ton_mwh': 0.65,
            'min_up_time_hours': 0.5,
            'min_down_time_hours': 0.25
        },
        'wind': {
            'capacity_mw': 500,
            'min_output_mw': 0,
            'variable_cost_mwh': 0.00,  # Zero marginal cost
            'startup_cost': 0,
            'shutdown_cost': 0,
            'ramp_rate_mw_hour': 500,  # Can vary rapidly
            'emissions_co2_ton_mwh': 0.0,
            'min_up_time_hours': 0,
            'min_down_time_hours': 0,
            'variability': True,  # Output depends on wind
            'forecast_accuracy': 0.85  # 15% forecast error
        },
        'solar': {
            'capacity_mw': 300,
            'min_output_mw': 0,
            'variable_cost_mwh': 0.00,
            'startup_cost': 0,
            'shutdown_cost': 0,
            'ramp_rate_mw_hour': 300,
            'emissions_co2_ton_mwh': 0.0,
            'min_up_time_hours': 0,
            'min_down_time_hours': 0,
            'variability': True,  # Daytime only
            'forecast_accuracy': 0.90
        }
    }
    
    return sources

sources = define_generation_sources()

demand_patterns = {
    range(6, 10): 1850,    # Morning ramp
    range(17, 22): 2100,   # Evening peak
    range(22, 24): 1400,   # Overnight valley (partial)
    range(0, 6): 1400,     # Overnight valley (remaining)
}

# Default demand for hours not in patterns above
default_demand = 1650

# Generate sample demand profile
demand_profile = [
    next((base for hours, base in demand_patterns.items() if hour in hours), default_demand) + 
    np.random.randint(-50, 50)
    for hour in range(24)
]

# --- save (added) ---
import pandas as pd
pd.DataFrame(sources).T.to_csv(OUT / 'generation_sources.csv', index_label='source')
pd.DataFrame({'hour': range(24), 'demand_mw': demand_profile}).to_csv(OUT / 'demand_profile.csv', index=False)
