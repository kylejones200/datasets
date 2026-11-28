"""Synthetic data for "Time Series Forecasting with PyG Temporal in Python".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: node_features.csv, edge_weights.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

np.random.seed(42)

# ----- block -----
# Define the graph structure
n_nodes = 5
n_timesteps = 20

# ----- block -----
# Edges remain static (fully connected graph)
edges = np.array([[i, j] for i in range(n_nodes) for j in range(n_nodes) if i != j]).T

# ----- block -----
# Generate node features (random sensor readings over time)
features = [np.random.rand(n_nodes, 1) for _ in range(n_timesteps)]

# ----- block -----
# Generate edge weights (random but fixed over time)
edge_weights = [np.random.rand(edges.shape[1]) for _ in range(n_timesteps)]

# --- save (added) ---
import pandas as pd
pd.DataFrame(np.hstack(features).T, columns=[f'node_{i}' for i in range(n_nodes)]).to_csv(OUT / 'node_features.csv', index_label='t')
pd.DataFrame(np.vstack(edge_weights), columns=[f'{a}->{b}' for a, b in edges.T]).to_csv(OUT / 'edge_weights.csv', index_label='t')
