"""Synthetic data for "Forecasting Facilities Demand using Time Series Analysis for Return-to-Office Policies".

https://medium.com/@kyle-t-jones/forecasting-facilities-demand-using-time-series-analysis-for-return-to-office-policies-c388bd664e98

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: badge_events.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

# Set parameters for simulation
n_employees = 1000
n_days = 300

# Generate badge-in and badge-out times with variability
np.random.seed(42)
badge_data = []

for emp_id in range(1, n_employees + 1):
    for day in range(1, n_days + 1):
        if np.random.rand() < 0.6:  # 60% chance the employee comes to the office
            badge_in_time = np.random.normal(loc=9, scale=1)  # Around 9 AM
            badge_out_time = badge_in_time + np.random.normal(loc=8, scale=1.5)  # 8-hour shift
            badge_data.append([emp_id, day, max(7, min(11, badge_in_time)), max(15, min(20, badge_out_time))])

# Convert to DataFrame
df_badge = pd.DataFrame(badge_data, columns=["Employee_ID", "Day", "Badge_In", "Badge_Out"])

# Introduce "Coffee Badgers"
coffee_badger_percentage = 0.1  # 10% of employees are coffee badgers
coffee_badger_ids = np.random.choice(df_badge["Employee_ID"].unique(), 
                                     size=int(n_employees * coffee_badger_percentage), 
                                     replace=False)

# Update badge-out times for coffee badgers (leave within an hour)
df_badge.loc[df_badge["Employee_ID"].isin(coffee_badger_ids), "Badge_Out"] = df_badge.loc[
    df_badge["Employee_ID"].isin(coffee_badger_ids), "Badge_In"] + np.random.uniform(0.2, 1.0, 
    size=len(df_badge[df_badge["Employee_ID"].isin(coffee_badger_ids)]))

# Add a classification column
df_badge["Coffee_Badger"] = df_badge.apply(lambda row: 1 if row["Badge_Out"] - row["Badge_In"] < 1 else 0, axis=1)

# --- save (added) ---
df_badge.to_csv(OUT / 'badge_events.csv', index=False)
