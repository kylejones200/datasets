"""Synthetic data for "Using Ore Grade Forecasting from Sparse Drillholes to Drive Mining Decisions with Python".

https://medium.com/@kyle-t-jones/using-ore-grade-forecasting-from-sparse-drillholes-to-drive-mining-decisions-with-python-a6c30edb6332

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: drillholes.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

from scipy.spatial.distance import cdist

def generate_synthetic_drillhole_data(num_holes=100, domain_size=1000, seed=42):
    """
    Generate realistic synthetic drillhole assay data.
    
    Simulates gold deposit with spatial correlation matching
    typical orogenic gold system characteristics.
    
    Parameters:
    -----------
    num_holes : int
        Number of drillhole collar locations
    domain_size : float
        Domain extent in meters
    seed : int
        Random seed for reproducibility
    
    Returns:
    --------
    pd.DataFrame : Drillhole assay data with coordinates and grades
    """
    np.random.seed(seed)
    
    # Drillhole collar locations (UTM coordinates)
    x = np.random.uniform(0, domain_size, num_holes)
    y = np.random.uniform(0, domain_size, num_holes)
    z = np.random.uniform(-200, -50, num_holes)  # Depth below surface
    
    # Create spatial field with realistic correlation structure
    # Gold deposits show strong spatial correlation at short ranges
    correlation_range = 150  # meters
    
    # Background grade (log-normal distribution typical for gold)
    log_background = np.random.normal(-2, 0.5, num_holes)
    
    # Add spatially correlated component
    coords = np.column_stack([x, y, z])
    distances = cdist(coords, coords)
    correlation_matrix = np.exp(-(distances / correlation_range) ** 2)
    
    # Correlated random field
    cholesky = np.linalg.cholesky(correlation_matrix + np.eye(num_holes) * 0.01)
    correlated_field = cholesky @ np.random.normal(0, 1, num_holes)
    
    # Combine components
    log_grade = log_background + 0.8 * correlated_field
    grade_au_ppm = np.exp(log_grade)
    
    # Add high-grade shoots (common in orogenic gold)
    n_shoots = 3
    for _ in range(n_shoots):
        shoot_center = np.random.randint(0, num_holes)
        shoot_distances = np.linalg.norm(coords - coords[shoot_center], axis=1)
        shoot_influence = np.exp(-(shoot_distances / 80) ** 2)
        grade_au_ppm += shoot_influence * np.random.uniform(2, 8)
    
    # Create DataFrame
    drillholes = pd.DataFrame({
        'hole_id': [f'DH{i:03d}' for i in range(num_holes)],
        'x': x,
        'y': y,
        'z': z,
        'au_ppm': grade_au_ppm,
        'log_au_ppm': np.log(grade_au_ppm + 0.001)  # Avoid log(0)
    })
    
    return drillholes

drillholes = generate_synthetic_drillhole_data(num_holes=120)

# --- save (added) ---
drillholes.to_csv(OUT / 'drillholes.csv', index=False)
