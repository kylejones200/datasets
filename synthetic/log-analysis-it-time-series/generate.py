"""Synthetic data for "Log Analysis Using Time Series for IT Professionals".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: logs.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd

logs = [
    "2025-01-01 12:00:00, INFO, ResponseTime=200ms",
    "2025-01-01 12:01:00, ERROR, ResponseTime=500ms",
]

# ----- block -----
# Parsing logs into a DataFrame
parsed_logs = []
for log in logs:
    parts = log.split(", ")
    timestamp, level, metric = parts[0], parts[1], parts[2].split("=")[1]
    parsed_logs.append({"Timestamp": timestamp, "Level": level, "ResponseTime": int(metric[:-2])})

# ----- block -----
df = pd.DataFrame(parsed_logs)

# --- save (added) ---
df.to_csv(OUT / 'logs.csv', index=False)
