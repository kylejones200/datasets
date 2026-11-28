"""Synthetic data for "Identifying Pipeline Corrosion Risk Using ML for Integrity Management".

https://medium.com/@kyle-t-jones/identifying-pipeline-corrosion-risk-using-ml-for-integrity-management-f185ffd5e007

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: pipeline_joints.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np
import pandas as pd

def generate_pipeline_corrosion_data(n_joints=5000, random_seed=42):
    """
    Generate synthetic joint-level corrosion data.
    
    Features represent real integrity management data sources:
    - ILI metal loss measurements
    - CP survey potentials
    - Soil resistivity tests
    - Coating type and age
    - Environmental and consequence factors
    
    Returns:
        DataFrame with features and corrosion failure labels
    """
    rng = np.random.default_rng(random_seed)
    
    # Generate feature distributions matching field data
    df = pd.DataFrame({
        'age_years': rng.integers(1, 60, n_joints),
        'soil_resistivity': rng.normal(3000, 800, n_joints).clip(200, 8000),  # ohm-cm
        'cp_potential': rng.normal(-0.95, 0.08, n_joints),  # V vs Cu/CuSO4
        'coating': rng.choice(['FBE', 'PE', 'CoalTar', 'Tape'], n_joints, 
                              p=[0.4, 0.3, 0.2, 0.1]),
        'near_water': rng.choice([0, 1], n_joints, p=[0.8, 0.2]),
        'hca_distance_m': rng.exponential(1500, n_joints),  # High Consequence Area
        'pressure_psig': rng.normal(800, 60, n_joints),
        'temp_c': rng.normal(18, 8, n_joints),
        'ili_metal_loss': rng.beta(1.5, 10, n_joints) * 100  # percent wall thickness
    })
    
    # Generate failure labels using realistic corrosion physics
    # Key interactions:
    # - Age accelerates coating degradation
    # - CP only protective if coating intact
    # - Soil resistivity interacts with CP effectiveness
    # - Near-water locations have higher moisture (accelerates corrosion)
    # - Coating type affects long-term durability
    
    coating_degradation_map = {
        'FBE': 0.0,      # Fusion Bonded Epoxy - best durability
        'PE': 0.3,       # Polyethylene - good
        'CoalTar': 0.6,  # Coal Tar - moderate (legacy)
        'Tape': 0.9      # Tape wrap - poor (legacy)
    }
    
    risk_logit = (
        0.03 * df['age_years'] +                                        # Age effect
        -0.004 * df['soil_resistivity'] +                               # Low resistivity = high risk
        -3.0 * (df['cp_potential'] + 0.85) +                            # More negative = better protection
        df['near_water'] * 0.8 +                                        # Moisture effect
        df['coating'].map(coating_degradation_map).fillna(0) +         # Coating quality
        0.02 * df['ili_metal_loss']                                     # Measured damage
    )
    
    # Convert to probability
    prob = 1 / (1 + np.exp(-risk_logit))
    
    # Generate binary labels
    df['corrosion_fail'] = (rng.random(n_joints) < prob).astype(int)
    
    print(f"Generated {n_joints} pipeline joints:")
    print(f"  Age range: {df['age_years'].min()} - {df['age_years'].max()} years")
    print(f"  Soil resistivity: {df['soil_resistivity'].min():.0f} - {df['soil_resistivity'].max():.0f} ohm-cm")
    print(f"  CP potential: {df['cp_potential'].min():.3f} - {df['cp_potential'].max():.3f} V")
    print(f"  ILI metal loss: {df['ili_metal_loss'].min():.1f}% - {df['ili_metal_loss'].max():.1f}%")
    print(f"  Failure rate: {df['corrosion_fail'].mean():.1%}")
    print(f"  Coating distribution:")
    for coating, count in df['coating'].value_counts().items():
        print(f"    {coating}: {count} joints ({count/len(df)*100:.1f}%)")
    
    return df

# --- save (added) ---
df = generate_pipeline_corrosion_data()
df.to_csv(OUT / 'pipeline_joints.csv', index=False)
