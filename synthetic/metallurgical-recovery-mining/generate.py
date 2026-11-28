"""Synthetic data for "Predicting Metallurgical Recovery for Mining with Machine Learning".

https://medium.com/@kyle-t-jones/predicting-metallurgical-recovery-for-mining-with-machine-learning-a54f8f0de66c

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: ore_recovery.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

def generate_ore_recovery_dataset(n_samples=1000, random_seed=42):
    """
    Generate synthetic ore samples with recovery outcomes.
    
    Features represent:
    - Elemental assays (Au, Cu, Fe, S, As)
    - Rock hardness (Bond Work Index)
    - Processing parameters (grind size, pH, reagent dosage)
    - Mineralogy (mineral type classification)
    
    Recovery is generated using realistic metallurgical relationships.
    
    Returns:
        DataFrame with ore characteristics and recovery percentages
    """
    rng = np.random.default_rng(random_seed)
    
    # Mineral type distribution
    mineral_types = ['free_milling', 'sulfide_flotation', 'refractory_sulfide', 'oxide']
    mineral_probs = [0.3, 0.35, 0.25, 0.1]
    mineral_type = rng.choice(mineral_types, n_samples, p=mineral_probs)
    
    # Generate ore characteristics by mineral type
    df = pd.DataFrame({'mineral_type': mineral_type})
    
    # Gold grade (g/t) - log-normal distribution
    base_grade = rng.lognormal(0.5, 0.8, n_samples)
    df['Au_gt'] = np.clip(base_grade, 0.5, 15.0)
    
    # Sulfur content (%) - higher in sulfide ores
    sulfur_base = np.where(
        (df['mineral_type'] == 'sulfide_flotation') | (df['mineral_type'] == 'refractory_sulfide'),
        rng.normal(3.5, 1.2, n_samples),
        rng.normal(0.3, 0.2, n_samples)
    )
    df['S_pct'] = np.clip(sulfur_base, 0.01, 8.0)
    
    # Iron content (%) - correlated with sulfides
    df['Fe_pct'] = np.where(
        df['S_pct'] > 1.0,
        df['S_pct'] * 1.5 + rng.normal(0, 1, n_samples),
        rng.normal(2.0, 1.0, n_samples)
    )
    df['Fe_pct'] = np.clip(df['Fe_pct'], 0.5, 15.0)
    
    # Copper (ppm) - often co-occurs with gold in sulfides
    df['Cu_ppm'] = np.where(
        df['mineral_type'] == 'sulfide_flotation',
        rng.exponential(500, n_samples),
        rng.exponential(50, n_samples)
    )
    df['Cu_ppm'] = np.clip(df['Cu_ppm'], 5, 5000)
    
    # Arsenic (ppm) - penalty element in refractory ores
    df['As_ppm'] = np.where(
        df['mineral_type'] == 'refractory_sulfide',
        rng.exponential(800, n_samples),
        rng.exponential(50, n_samples)
    )
    df['As_ppm'] = np.clip(df['As_ppm'], 1, 3000)
    
    # Bond Work Index (kWh/t) - measure of ore hardness
    df['BWI'] = rng.normal(14, 3, n_samples)
    df['BWI'] = np.clip(df['BWI'], 8, 22)
    
    # Grind size (P80 microns) - finer grinding improves liberation
    df['grind_P80'] = rng.normal(75, 15, n_samples)
    df['grind_P80'] = np.clip(df['grind_P80'], 40, 120)
    
    # pH (processing circuit)
    df['pH'] = rng.normal(10.5, 0.8, n_samples)
    df['pH'] = np.clip(df['pH'], 8.5, 12.5)
    
    # Reagent dosage (g/t) - cyanide or flotation collectors
    df['reagent_dosage'] = rng.normal(500, 150, n_samples)
    df['reagent_dosage'] = np.clip(df['reagent_dosage'], 200, 1200)
    
    # Generate recovery using metallurgical relationships
    
    # Base recovery by mineral type
    base_recovery_map = {
        'free_milling': 92.0,
        'sulfide_flotation': 87.0,
        'refractory_sulfide': 75.0,
        'oxide': 85.0
    }
    base_recovery = df['mineral_type'].map(base_recovery_map)
    
    # Grade effect (higher grades slightly easier to recover)
    grade_bonus = 2.0 * np.log1p(df['Au_gt']) / np.log1p(5.0)
    
    # Sulfur penalty (refractory behavior)
    sulfur_penalty = -1.5 * np.maximum(0, df['S_pct'] - 2.0)
    
    # Grind size effect (finer grinding improves liberation)
    # Optimal around 75 microns, penalty for coarse or excessively fine
    grind_effect = -0.08 * (df['grind_P80'] - 75)**2 / 100
    
    # Hardness/grind interaction (harder ore needs finer grinding)
    liberation_effect = np.where(
        df['BWI'] > 15,
        -0.3 * np.maximum(0, df['grind_P80'] - 70),
        0
    )
    
    # pH effect (optimal range 10-11 for cyanidation)
    ph_effect = -0.5 * np.abs(df['pH'] - 10.5)
    
    # Arsenic penalty (interferes with leaching)
    as_penalty = -0.003 * df['As_ppm']
    
    # Reagent effect (diminishing returns)
    reagent_effect = 3.0 * np.log1p(df['reagent_dosage'] / 500) - 1.0
    
    # Combine effects
    recovery = (
        base_recovery +
        grade_bonus +
        sulfur_penalty +
        grind_effect +
        liberation_effect +
        ph_effect +
        as_penalty +
        reagent_effect +
        rng.normal(0, 2.5, n_samples)  # Process noise
    )
    
    df['recovery_pct'] = np.clip(recovery, 45, 98)
    
    print(f"Generated {n_samples} ore samples:")
    print(f"  Au grade: {df['Au_gt'].min():.2f} - {df['Au_gt'].max():.2f} g/t (mean: {df['Au_gt'].mean():.2f})")
    print(f"  Recovery: {df['recovery_pct'].min():.1f}% - {df['recovery_pct'].max():.1f}% (mean: {df['recovery_pct'].mean():.1f}%)")
    print(f"  Sulfur: {df['S_pct'].min():.2f}% - {df['S_pct'].max():.2f}% (mean: {df['S_pct'].mean():.2f}%)")
    print(f"  BWI: {df['BWI'].min():.1f} - {df['BWI'].max():.1f} kWh/t (mean: {df['BWI'].mean():.1f})")
    print(f"\nMineral Type Distribution:")
    for mtype, count in df['mineral_type'].value_counts().items():
        print(f"  {mtype}: {count} samples ({count/len(df)*100:.1f}%)")
    
    return df

# --- save (added) ---
df = generate_ore_recovery_dataset(n_samples=1000, random_seed=42)
df.to_csv(OUT / 'ore_recovery.csv', index=False)
