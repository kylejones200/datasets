"""Synthetic data for "Inspection Infrastructure for Anomalies in Aerial Images with DINOv2".

https://medium.com/@kyle-t-jones/inspection-infrastructure-for-anomalies-in-aerial-images-with-dinov2-362dfccd288d

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: tiles.csv, embeddings.npy (not hosted)
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np  # (added)
volume_path = '/Volumes/catalog/schema/aerial_imagery'  # placeholder; the article passes its Unity Catalog volume  # (added)

n_images = 10000  # Typical for 100km corridor segment

# Generate realistic metadata
metadata = []
for i in range(n_images):
    # Simulate 100km N-S corridor
    lon = -102.0 + (i % 20) * 0.01  # 20 tiles wide (~10km)
    lat = 34.0 + (i // 20) * 0.005  # 500 tiles long (~100km)

    metadata.append({
        'tile_id': f'TILE_{i:06d}',
        'image_path': f'{volume_path}/tile_{i:06d}.jpg',
        'longitude': lon,
        'latitude': lat,
        'date': '2024-01-15',
        'resolution_m': 0.5,
        'patch_size_m': 256  # 512 pixels @ 0.5m = 256m patch
    })

image_metadata = metadata  # (added)

np.random.seed(42)

# Define "normal" patterns and "anomaly" patterns
# 94% normal infrastructure, 6% anomalies
anomaly_rate = 0.06
n_images = len(image_metadata)
n_anomalies = int(n_images * anomaly_rate)

# Assign anomaly types
anomaly_types = np.zeros(n_images, dtype=int)
anomaly_indices = np.random.choice(n_images, n_anomalies, replace=False)

# Anomaly type distribution:
# 0 = normal (94%)
# 1 = vegetation intrusion (3%)
# 2 = equipment/activity (2%)
# 3 = surface damage (1%)
for idx in anomaly_indices[:int(n_anomalies * 0.5)]:
    anomaly_types[idx] = 1  # Vegetation
for idx in anomaly_indices[int(n_anomalies * 0.5):int(n_anomalies * 0.83)]:
    anomaly_types[idx] = 2  # Equipment
for idx in anomaly_indices[int(n_anomalies * 0.83):]:
    anomaly_types[idx] = 3  # Damage

# Generate embeddings with cluster structure
embeddings = []

for i, anom_type in enumerate(anomaly_types):
    if anom_type == 0:  # Normal infrastructure
        # Tight cluster around zero
        emb = np.random.randn(384) * 0.3
    elif anom_type == 1:  # Vegetation intrusion
        # Cluster shifted in "green direction"
        emb = np.random.randn(384) * 0.4 + np.array([0.5] * 384)
    elif anom_type == 2:  # Equipment
        # Outliers with high variance
        emb = np.random.randn(384) * 0.8 + np.array([1.5] * 384)
    else:  # Surface damage
        # Different direction outliers
        emb = np.random.randn(384) * 0.6 + np.array([-1.0] * 384)

    embeddings.append(emb)

# --- save (added) ---
import pandas as pd
tiles = pd.DataFrame(metadata).drop(columns=['image_path'])
tiles['anomaly_type'] = anomaly_types  # 0 normal, 1 vegetation, 2 equipment, 3 surface damage
tiles.to_csv(OUT / 'tiles.csv', index=False)
np.save(OUT / 'embeddings.npy', np.asarray(embeddings, dtype=np.float32))  # 10,000 x 384; not hosted, run this file to rebuild
