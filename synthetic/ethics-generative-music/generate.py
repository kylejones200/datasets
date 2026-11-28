"""Synthetic data for "Ethical and Philosophical Considerations".



Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. The article sets no seed; this file adds np.random.seed(42) so the output is fixed. Run: python generate.py
Writes: melodies_compared.csv, folk_melody.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
np.random.seed(42)

ai_melody = ["C", "E", "G", "B"]
human_melody = ["C", "D", "E", "G"]

folk_scale = ["D", "E", "F#", "G", "A", "B", "C#", "D"]
generated_folk_melody = [np.random.choice(folk_scale) for _ in range(8)]

# --- save (added) ---
import pandas as pd
pd.DataFrame({'ai_melody': ai_melody, 'human_melody': human_melody}).to_csv(OUT / 'melodies_compared.csv', index=False)
pd.DataFrame({'note': generated_folk_melody}).to_csv(OUT / 'folk_melody.csv', index_label='position')
