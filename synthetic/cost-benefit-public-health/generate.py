"""Synthetic data for "Cost-Benefit Analysis in Public Policy".

https://medium.com/@kyle-t-jones/cost-benefit-analysis-in-public-policy-5d34a0a56163

Reproduces the article's own data-generation code, copied verbatim from the
published article. Run: python generate.py
Writes: program_cashflows.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import pandas as pd
import numpy as np

years = np.arange(0, 11)

# Costs decline slightly as startup costs are front-loaded
program_costs = np.linspace(5_000_000, 2_000_000, len(years))

# Healthcare savings and productivity gains increase over time
healthcare_savings = np.linspace(1_000_000, 10_000_000, len(years))
productivity_gains = np.linspace(500_000, 4_000_000, len(years))

# Create DataFrame
data = pd.DataFrame({
    'year': years,
    'program_costs': program_costs,
    'healthcare_savings': healthcare_savings,
    'productivity_gains': productivity_gains
})

# --- save (added) ---
data.to_csv(OUT / 'program_cashflows.csv', index=False)
