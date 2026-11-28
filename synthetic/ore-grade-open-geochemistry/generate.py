"""Synthetic data for "Forecasting Ore Grade Variability with Open Geochemistry and Machine Learning".

https://medium.com/@kyle-t-jones/forecasting-ore-grade-variability-with-open-geochemistry-and-machine-learning-e9b08c45f9af

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: geochemistry_samples.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd

import numpy as np

def fetch_geochemical_data(region_bounds=None):
    """
    Fetch geochemical data from Geoscience Australia.
    
    For demonstration, we generate synthetic data matching NGSA structure.
    In production, download from: https://ecat.ga.gov.au/geonetwork/srv/eng/catalog.search#/metadata/122101
    
    Returns:
        GeoDataFrame with sample locations and element concentrations
    """
    np.random.seed(42)
    
    # Western Australia region (Goldfields-Esperance)
    n_samples = 250
    
    # Generate spatially correlated sampling
    lon = np.random.uniform(118.0, 123.0, n_samples)
    lat = np.random.uniform(-32.0, -28.0, n_samples)
    
    # Create realistic gold distribution with spatial correlation
    # Gold tends to cluster in mineralized zones
    x_norm = (lon - lon.min()) / (lon.max() - lon.min())
    y_norm = (lat - lat.min()) / (lat.max() - lat.min())
    
    # Create mineralized "zones" using Gaussian blobs
    zone1 = np.exp(-((x_norm - 0.3)**2 + (y_norm - 0.4)**2) / 0.01)
    zone2 = np.exp(-((x_norm - 0.7)**2 + (y_norm - 0.6)**2) / 0.015)
    zone3 = np.exp(-((x_norm - 0.5)**2 + (y_norm - 0.2)**2) / 0.008)
    
    mineralization = zone1 + zone2 + zone3
    
    # Gold concentration (log-normal distribution)
    log_au_base = mineralization * 3.0 + np.random.randn(n_samples) * 0.5
    au_ppm = np.exp(log_au_base) * 0.01  # Convert to ppm
    au_ppm = np.clip(au_ppm, 0.001, 5.0)  # Realistic range
    
    # Pathfinder elements correlated with gold
    cu_ppm = au_ppm * 50 + np.random.randn(n_samples) * 10
    as_ppm = au_ppm * 30 + np.random.randn(n_samples) * 5
    pb_ppm = au_ppm * 20 + np.random.randn(n_samples) * 8
    s_pct = au_ppm * 0.3 + np.random.randn(n_samples) * 0.1
    fe_pct = 4.0 + mineralization * 2.0 + np.random.randn(n_samples) * 1.0
    
    # Lithology (categorical)
    lithology_types = ['granite', 'basalt', 'sediment', 'greenstone']
    lithology_probs = mineralization / mineralization.sum()
    lithology_probs = np.column_stack([
        lithology_probs * 0.2,  # granite
        lithology_probs * 0.3,  # basalt
        (1 - lithology_probs) * 0.3,  # sediment
        lithology_probs * 0.4  # greenstone (favorable)
    ])
    lithology_probs = lithology_probs / lithology_probs.sum(axis=1, keepdims=True)
    lithology = np.array([np.random.choice(lithology_types, p=probs) 
                          for probs in lithology_probs])
    
    df = pd.DataFrame({
        'longitude': lon,
        'latitude': lat,
        'Au': au_ppm,
        'Cu': cu_ppm,
        'As': as_ppm,
        'Pb': pb_ppm,
        'S': s_pct,
        'Fe': fe_pct,
        'lithology': lithology,
        'sample_id': [f'NGSA_{i:04d}' for i in range(n_samples)]
    })
    
    return df

df = fetch_geochemical_data()

# --- save (added) ---
df.to_csv(OUT / 'geochemistry_samples.csv', index=False)
