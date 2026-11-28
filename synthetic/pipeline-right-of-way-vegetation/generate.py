"""Synthetic data for "Mapping Right-of-Way for Pipeline Management: Looking at Vegetation Patterns with Clustering".

https://medium.com/@kyle-t-jones/mapping-right-of-way-for-pipeline-management-looking-at-vegetation-patterns-with-clustering-bf4e2614b24a

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: row_tiles_walkthrough.csv, row_tiles.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

np.random.seed(9)
N_tiles = 150
df_row = pd.DataFrame({
    'tile_id': range(1, N_tiles + 1),
    'chainage_km': np.linspace(0, 150, N_tiles),
    'longitude': np.random.uniform(-110.5, -109.5, N_tiles),
    'latitude': np.random.uniform(35.0, 36.0, N_tiles),
    'ndvi_mean': np.random.uniform(0.1, 0.8, N_tiles),
    'ndvi_std': np.random.uniform(0.01, 0.2, N_tiles),
    'texture_glcm': np.random.uniform(0.05, 0.5, N_tiles),
    'thermal_anomaly_score': np.random.normal(0, 0.3, N_tiles),
    'bare_soil_fraction': np.random.uniform(0, 0.7, N_tiles)
})
# Create realistic patterns
# Cluster 0: Dense vegetation (forest)
forest_indices = np.random.choice(N_tiles, size=40, replace=False)
df_row.loc[forest_indices, 'ndvi_mean'] = np.random.uniform(0.65, 0.80, 40)
df_row.loc[forest_indices, 'ndvi_std'] = np.random.uniform(0.10, 0.20, 40)
df_row.loc[forest_indices, 'bare_soil_fraction'] = np.random.uniform(0.0, 0.10, 40)
# Cluster 1: Bare soil (recent clearing or disturbance)
bare_indices = np.random.choice([i for i in range(N_tiles) if i not in forest_indices], size=25, replace=False)
df_row.loc[bare_indices, 'ndvi_mean'] = np.random.uniform(0.1, 0.25, 25)
df_row.loc[bare_indices, 'bare_soil_fraction'] = np.random.uniform(0.60, 0.85, 25)
df_row.loc[bare_indices, 'thermal_anomaly_score'] = np.random.uniform(0.3, 0.8, 25)

df_walkthrough = df_row.copy()  # (added)

np.random.seed(9)
N = 150
data = {
    'tile_id': range(1, N + 1),
    'chainage_km': np.linspace(0, 150, N),
    'longitude': np.random.uniform(-110.5, -109.5, N),
    'latitude': np.random.uniform(35.0, 36.0, N),
    'ndvi_mean': np.random.uniform(0.1, 0.8, N),
    'ndvi_std': np.random.uniform(0.01, 0.2, N),
    'texture_glcm': np.random.uniform(0.05, 0.5, N),
    'thermal_anomaly_score': np.random.normal(0, 0.3, N),
    'bare_soil_fraction': np.random.uniform(0, 0.7, N)
}
df_row = pd.DataFrame(data)

# --- save (added) ---
df_walkthrough.to_csv(OUT / 'row_tiles_walkthrough.csv', index=False)  # walkthrough, with forest and bare-soil patterns
df_row.to_csv(OUT / 'row_tiles.csv', index=False)  # complete Databricks script
