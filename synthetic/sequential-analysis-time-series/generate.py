"""Synthetic data for "Sequential Analysis with Time Series Methods".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: golf_swing.csv, wine_spectra.csv, chess_moves.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

swing_data = np.sin(np.linspace(0, 2 * np.pi, 100)) * 30 + 90  # Hip angle

import pandas as pd

data = pd.DataFrame({
    'Peak1': [1.2, 0.8, 1.0, 1.5, 0.9],
    'Peak2': [0.6, 0.4, 0.7, 0.5, 0.6],
    'Peak3': [0.3, 0.2, 0.4, 0.3, 0.2],
    'WineType': ['Red', 'White', 'Red', 'Red', 'White']
})

chess_sequences = [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [3, 2, 1, 4, 5]]
next_moves = [6, 1, 6]  # Next move in each sequence

# --- save (added) ---
pd.DataFrame({'frame': range(len(swing_data)), 'hip_angle_deg': swing_data}).to_csv(OUT / 'golf_swing.csv', index=False)
data.to_csv(OUT / 'wine_spectra.csv', index=False)
pd.DataFrame({'sequence': [' '.join(map(str, s)) for s in chess_sequences], 'next_move': next_moves}).to_csv(OUT / 'chess_moves.csv', index=False)
