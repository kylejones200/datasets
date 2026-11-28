"""Synthetic data for "Algorithmic Composition and Generative Music".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(120) so the output is fixed. Seed 120 is the first seed for which the article's walk stays inside the four states its transition matrix defines (it has no rows for 67 or 69, so most seeds raise KeyError). Run: python generate.py
Writes: random_melody.csv, markov_melody.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(120)

import numpy as np

scale = [60, 62, 64, 65, 67, 69, 71, 72]  # C Major scale
random_melody = np.random.choice(scale, size=8)

transition_matrix = {
    60: [62, 64, 65, 67],
    62: [60, 64, 67],
    64: [62, 65, 69],
    65: [60, 64, 67, 69],
}

current_note = 60
generated_melody = [current_note]

# ----- block -----
for _ in range(10):
    current_note = np.random.choice(transition_matrix[current_note])
    generated_melody.append(current_note)

# --- save (added) ---
import pandas as pd
pd.DataFrame({'position': range(len(random_melody)), 'midi_pitch': random_melody}).to_csv(OUT / 'random_melody.csv', index=False)
pd.DataFrame({'position': range(len(generated_melody)), 'midi_pitch': generated_melody}).to_csv(OUT / 'markov_melody.csv', index=False)
