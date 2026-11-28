"""Synthetic data for "Change Detection with Satellite Monitoring for Mine Tailings using Python".

https://medium.com/@kyle-t-jones/change-detection-with-satellite-monitorin-for-mine-tailings-using-python-fe9415b09bd8

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: sentinel2_like_observations.csv, insar_displacement.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def fetch_sentinel2_data(latitude, longitude, start_date, end_date, cloud_threshold=20):
    """
    Fetch Sentinel-2 imagery for tailings dam monitoring.
    
    Uses Sentinel Hub or Google Earth Engine API to retrieve
    10m resolution multispectral data with cloud filtering.
    
    Parameters:
    -----------
    latitude : float
        Center latitude of tailings facility
    longitude : float
        Center longitude of tailings facility
    start_date : str
        Start date in 'YYYY-MM-DD' format
    end_date : str
        End date in 'YYYY-MM-DD' format
    cloud_threshold : float
        Maximum cloud cover percentage to accept
    
    Returns:
    --------
    pd.DataFrame : Time series of surface reflectance values
    """
    # This generates realistic synthetic Sentinel-2 data
    # In production, use Sentinel Hub API or Google Earth Engine
    
    dates = pd.date_range(start=start_date, end=end_date, freq='5D')  # Sentinel-2 revisit
    
    observations = []
    for date in dates:
        # Skip some observations for cloud cover
        if np.random.random() > (cloud_threshold / 100):
            # Sentinel-2 bands (surface reflectance 0-1)
            blue = 0.08 + np.random.normal(0, 0.01)
            green = 0.12 + np.random.normal(0, 0.01)
            red = 0.15 + np.random.normal(0, 0.01)
            nir = 0.35 + np.random.normal(0, 0.02)
            swir1 = 0.25 + np.random.normal(0, 0.015)
            swir2 = 0.18 + np.random.normal(0, 0.012)
            
            # Calculate indices
            ndvi = (nir - red) / (nir + red + 0.0001)
            ndwi = (green - nir) / (green + nir + 0.0001)
            ndti = (swir1 - swir2) / (swir1 + swir2 + 0.0001)  # Normalized Difference Turbidity Index
            
            observations.append({
                'date': date,
                'blue': blue,
                'green': green,
                'red': red,
                'nir': nir,
                'swir1': swir1,
                'swir2': swir2,
                'ndvi': ndvi,
                'ndwi': ndwi,
                'ndti': ndti,
                'cloud_cover': np.random.uniform(0, cloud_threshold),
                'latitude': latitude,
                'longitude': longitude
            })
    
    return pd.DataFrame(observations)

facility_lat, facility_lon = -25.5, -50.3
imagery = fetch_sentinel2_data(facility_lat, facility_lon, '2022-01-01', '2024-01-01')

def simulate_insar_displacement(num_dates=50, deformation_rate_mm_year=15):
    """
    Simulate InSAR displacement measurements for tailings dam.
    
    Real implementation would use Sentinel-1 SAR data processed
    through InSAR techniques to measure millimeter-scale ground motion.
    
    Parameters:
    -----------
    num_dates : int
        Number of acquisition dates
    deformation_rate_mm_year : float
        Annual deformation rate in millimeters
    
    Returns:
    --------
    pd.DataFrame : Displacement time series
    """
    dates = pd.date_range(start='2022-01-01', periods=num_dates, freq='12D')
    
    # Progressive deformation with noise
    days_elapsed = np.arange(num_dates) * 12
    years_elapsed = days_elapsed / 365
    
    # Linear deformation trend
    expected_displacement_mm = years_elapsed * deformation_rate_mm_year
    
    # Add measurement noise and atmospheric effects
    noise_mm = np.random.normal(0, 2, num_dates)  # 2mm standard error
    atmospheric_mm = np.random.normal(0, 3, num_dates) * np.sin(days_elapsed / 30)  # Seasonal atmospheric effects
    
    measured_displacement_mm = expected_displacement_mm + noise_mm + atmospheric_mm
    
    # Add acceleration in recent period (warning sign)
    recent_mask = num_dates - 10
    measured_displacement_mm[recent_mask:] += np.linspace(0, 20, 10)
    
    displacement_data = pd.DataFrame({
        'date': dates,
        'displacement_mm': measured_displacement_mm,
        'displacement_uncertainty_mm': np.abs(noise_mm) + 1.5,
        'coherence': np.random.uniform(0.7, 0.95, num_dates)  # InSAR coherence measure
    })
    
    return displacement_data

displacement = simulate_insar_displacement(num_dates=60, deformation_rate_mm_year=15)

# --- save (added) ---
imagery.to_csv(OUT / 'sentinel2_like_observations.csv', index=False)
displacement.to_csv(OUT / 'insar_displacement.csv', index=False)
