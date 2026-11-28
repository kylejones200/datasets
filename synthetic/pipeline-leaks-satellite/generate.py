"""Synthetic data for "Detecting Pipeline Leaks from Space: Multi-Sensor Satellite Monitoring at Scale with Databricks".

https://medium.com/@kyle-t-jones/detecting-pipeline-leaks-from-space-multi-sensor-satellite-monitoring-at-scale-with-databricks-6d28bc1e4eea

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. The article builds these rows inside a Spark ingest function it never calls; this file runs the row loop for January 2024. Run: python generate.py
Writes: tropomi_like_ch4.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

import pandas as pd  # (added)
date_range = ('2024-01-01', '2024-01-31')  # the article never calls the ingest function, so no date range is given  # (added)

import numpy as np
from datetime import datetime, timedelta

start_date, end_date = date_range
dates = pd.date_range(start_date, end_date, freq='D')

rows = []
for date in dates:
    # Generate synthetic CH4 observations near ROW
    # Normal background: 1850 ± 30 ppb
    # Leak signature: +20 to +80 ppb enhancement
    for _ in range(100):  # 100 observations per day
        lat = 34.0 + np.random.randn() * 0.5
        lon = -102.0 + np.random.randn() * 0.5
        baseline_ch4 = 1850 + np.random.randn() * 30

        # Inject leak signature (5% of obs)
        if np.random.rand() < 0.05:
            baseline_ch4 += np.random.uniform(20, 80)

        rows.append({
            'observation_id': f"TROPO_{date.strftime('%Y%m%d')}_{_}",
            'date': date,
            'time_utc': datetime.combine(date, datetime.min.time()),
            'latitude': lat,
            'longitude': lon,
            'ch4_column_ppb': baseline_ch4,
            'ch4_precision_ppb': 15.0,
            'qa_value': 0.85
        })

# --- save (added) ---
pd.DataFrame(rows).to_csv(OUT / 'tropomi_like_ch4.csv', index=False)
