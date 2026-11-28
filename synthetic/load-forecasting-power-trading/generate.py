"""Synthetic data for "Getting started with Load Forecasting for Power Trading using Data Analytics for Energy Markets".

https://medium.com/@kyle-t-jones/load-forecasting-for-power-trading-getting-started-with-analytics-for-energy-markets-3d6f6762c94f

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. The article stamps rows with datetime.now(); this file fixes that at 2026-11-27 so the output does not change from day to day. Run: python generate.py
Writes: load_curve_one_day.csv, week_ahead_hourly.csv, historical_ten_days.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_realistic_load_curve(base_load_mw=9300, date=None):
    """
    Generate 24-hour load curve with realistic intraday patterns.
    
    Parameters:
    -----------
    base_load_mw : float
        System peak capacity in megawatts
    date : datetime
        Reference date for the load curve
    
    Returns:
    --------
    pd.DataFrame : Hourly load data with load factor and pricing
    """
    if date is None:
        date = datetime(2026, 11, 27).replace(hour=0, minute=0, second=0, microsecond=0)
    
    hourly_data = []
    
    for hour in range(24):
        # Load factor varies throughout the day
        if 6 <= hour <= 9:  # Morning ramp
            load_factor = 0.85 + np.random.uniform(-0.03, 0.03)
        elif 17 <= hour <= 21:  # Evening peak
            load_factor = 0.95 + np.random.uniform(-0.03, 0.03)
        elif 22 <= hour <= 5:  # Night valley
            load_factor = 0.60 + np.random.uniform(-0.03, 0.03)
        else:  # Day hours
            load_factor = 0.75 + np.random.uniform(-0.03, 0.03)
        
        peak_load = base_load_mw * load_factor
        average_load = peak_load * 0.70
        
        # Price correlates with load
        base_price = 82.44  # $/MWh
        price_multiplier = 0.8 + (load_factor * 0.4)
        lmp_price = base_price * price_multiplier
        
        hourly_data.append({
            'timestamp': date + timedelta(hours=hour),
            'hour': hour,
            'peak_load_mw': peak_load,
            'average_load_mw': average_load,
            'load_factor': load_factor,
            'lmp_price': lmp_price
        })
    
    return pd.DataFrame(hourly_data)

load_data = generate_realistic_load_curve()

def forecast_week_ahead(base_load_mw=9300, days=7):
    """
    Generate week-ahead load forecast incorporating daily patterns.
    
    Accounts for:
    - Weekday vs weekend patterns
    - Seasonal load variations
    - Weather-driven demand shifts
    """
    forecast_data = []
    start_date = datetime(2026, 11, 27).replace(hour=0, minute=0, second=0, microsecond=0)
    
    for day in range(days):
        current_date = start_date + timedelta(days=day)
        weekday = current_date.weekday()
        
        # Weekend load patterns differ from weekdays
        if weekday >= 5:  # Weekend
            daily_base = base_load_mw * 0.85
        else:  # Weekday
            daily_base = base_load_mw
        
        # Generate hourly data for this day
        daily_curve = generate_realistic_load_curve(daily_base, current_date)
        daily_curve['day_of_week'] = weekday
        daily_curve['day_type'] = 'Weekend' if weekday >= 5 else 'Weekday'
        
        forecast_data.append(daily_curve)
    
    # Combine all days
    full_forecast = pd.concat(forecast_data, ignore_index=True)
    
    # Calculate daily aggregates
    daily_summary = full_forecast.groupby(full_forecast['timestamp'].dt.date).agg({
        'peak_load_mw': 'max',
        'average_load_mw': 'mean',
        'lmp_price': ['mean', 'max'],
        'load_factor': 'mean'
    }).round(2)
    
    return full_forecast, daily_summary

week_forecast, week_summary = forecast_week_ahead()

historical_periods = 10
historical_data = []
for _ in range(historical_periods):
    period_data = generate_realistic_load_curve()
    historical_data.append(period_data)
historical_df = pd.concat(historical_data, ignore_index=True)

# --- save (added) ---
load_data.to_csv(OUT / 'load_curve_one_day.csv', index=False)
week_forecast.to_csv(OUT / 'week_ahead_hourly.csv', index=False)
historical_df.to_csv(OUT / 'historical_ten_days.csv', index=False)
