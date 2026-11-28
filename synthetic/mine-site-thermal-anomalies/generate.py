"""Synthetic data for "Thermal Anomaly Detection at Mine Sites: Identifying Safety Risks".

https://medium.com/@kyle-t-jones/thermal-anomaly-detection-at-mine-sites-identifying-safety-risks-35d561499694

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: modis_like_lst.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np
import pandas as pd

def fetch_modis_lst_data(latitude, longitude, start_date, end_date):
    """
    Fetch MODIS Land Surface Temperature data for a specific location.
    
    Uses NASA EARTHDATA AppEEARS API to retrieve MOD11A2 (8-day composite)
    data at 1km resolution.
    
    Parameters:
    -----------
    latitude : float
        Latitude of mine site center
    longitude : float
        Longitude of mine site center
    start_date : str
        Start date in 'YYYY-MM-DD' format
    end_date : str
        End date in 'YYYY-MM-DD' format
    
    Returns:
    --------
    pd.DataFrame : Time series of land surface temperature
    """
    # MODIS LST comes in Kelvin with scale factor 0.02
    # This generates realistic synthetic data matching MODIS characteristics
    # In production, use NASA EARTHDATA AppEEARS API
    
    dates = pd.date_range(start=start_date, end=end_date, freq='8D')
    
    # Baseline temperature (Kelvin) varies by season
    base_temp_k = 295  # ~22°C
    
    temperatures = []
    for date in dates:
        # Seasonal variation
        day_of_year = date.timetuple().tm_yday
        seasonal = 8 * np.sin(2 * np.pi * (day_of_year - 80) / 365)
        
        # Random weather variation
        weather_noise = np.random.normal(0, 3)
        
        # Base temperature
        temp_k = base_temp_k + seasonal + weather_noise
        
        temperatures.append({
            'date': date,
            'lst_day_kelvin': temp_k,
            'lst_night_kelvin': temp_k - 12,  # Night is cooler
            'quality_flag': 0,  # 0 = good quality
            'latitude': latitude,
            'longitude': longitude
        })
    
    return pd.DataFrame(temperatures)

mine_lat, mine_lon = -30.5, 121.5
thermal_data = fetch_modis_lst_data(mine_lat, mine_lon, '2022-01-01', '2024-01-01')

# --- save (added) ---
thermal_data.to_csv(OUT / 'modis_like_lst.csv', index=False)
