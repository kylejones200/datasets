"""Synthetic data for "Flow Assurance Risk Prediction: Preventing Wax and Hydrate Blockages in Subsea Pipelines".

https://medium.com/@kyle-t-jones/flow-assurance-risk-prediction-preventing-wax-and-hydrate-blockages-in-subsea-pipelines-3b78edadb561

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: pipeline_telemetry.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

def generate_pipeline_telemetry(n_segments=4000, seed=77):
    """
    Generate realistic pipeline segment telemetry data.
    
    Simulates subsea production system with multiple crude types,
    varying thermal conditions, and flow regimes.
    
    Parameters:
    -----------
    n_segments : int
        Number of pipeline segments to simulate
    seed : int
        Random seed for reproducibility
    
    Returns:
    --------
    pd.DataFrame : Pipeline telemetry with flow assurance parameters
    """
    rng = np.random.default_rng(seed)
    
    # Crude oil types with different wax appearance temperatures (WAT)
    crude_types = ['light_sweet', 'medium', 'heavy_waxy']
    crude_probs = [0.5, 0.35, 0.15]  # Production mix
    crude = rng.choice(crude_types, n_segments, p=crude_probs)
    
    # Wax Appearance Temperature (°C) - temperature below which wax precipitates
    # Heavy waxy crudes have higher WAT (~35°C), lighter crudes lower (~27°C)
    wat_celsius = np.where(
        crude == 'heavy_waxy',
        rng.normal(35, 2, n_segments),
        rng.normal(27, 2, n_segments)
    )
    
    # Pipeline inlet and outlet temperatures
    temp_in_celsius = rng.normal(32, 4, n_segments)  # Wellhead temperature
    temp_out_celsius = temp_in_celsius - rng.normal(3, 2, n_segments).clip(0.5, 10)  # Cooling along pipeline
    
    # Operating pressure (bar)
    pressure_bar = rng.normal(55, 6, n_segments)
    
    # Flow rate (thousands of standard cubic meters per hour)
    flow_ksm3h = rng.normal(2.0, 0.6, n_segments).clip(0.3, 4.0)
    
    # Shear rate proxy (flow velocity / viscosity factor)
    # Higher shear inhibits wax deposition
    shear_proxy = 0.3 * flow_ksm3h / (pressure_bar / 50)
    
    # Chemical inhibitor injection (0 = no injection, 1 = active)
    inhibitor_active = rng.choice([0, 1], n_segments, p=[0.7, 0.3])
    
    # Water cut (fraction of produced water in flow stream)
    water_cut = rng.beta(2, 10, n_segments)  # Typically low but some wells have high water
    
    # Calculate thermal margin (WAT - average pipeline temperature)
    # Positive margin = temperature below WAT = wax risk
    avg_temp = 0.5 * (temp_in_celsius + temp_out_celsius)
    thermal_margin = wat_celsius - avg_temp
    
    # Risk probability based on physical mechanisms
    # Higher risk when:
    # - Thermal margin is positive (temp below WAT)
    # - High water cut (hydrate risk)
    # - Heavy waxy crude
    # - No inhibitor
    # - Low shear (allows deposition)
    base_logit = (
        0.8 * (thermal_margin > 0) +      # Below WAT
        0.4 * (thermal_margin > 2) +      # Well below WAT
        0.3 * (water_cut > 0.2) +         # High water content
        0.3 * (crude == 'heavy_waxy') -   # Waxy crude
        0.4 * inhibitor_active -           # Chemical protection
        0.3 * (shear_proxy > 0.9)         # High shear prevents deposition
    )
    
    # Convert to probability (logistic function)
    risk_probability = 1 / (1 + np.exp(-(base_logit - 0.4)))
    
    # Generate binary risk labels
    risk_observed = (rng.random(n_segments) < risk_probability).astype(int)
    
    # Create DataFrame
    telemetry = pd.DataFrame({
        'crude_type': crude,
        'wat_celsius': wat_celsius,
        'temp_in_celsius': temp_in_celsius,
        'temp_out_celsius': temp_out_celsius,
        'pressure_bar': pressure_bar,
        'flow_ksm3h': flow_ksm3h,
        'shear_proxy': shear_proxy,
        'inhibitor_active': inhibitor_active,
        'water_cut': water_cut,
        'risk_observed': risk_observed
    })
    
    return telemetry

pipeline_data = generate_pipeline_telemetry(n_segments=4000)

# --- save (added) ---
pipeline_data.to_csv(OUT / 'pipeline_telemetry.csv', index=False)
