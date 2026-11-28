# Synthetic data for "Algorithmic Composition and Generative Music"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | random_melody.csv 8 rows x 2 columns; markov_melody.csv 11 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 120 added because the article sets none |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/algorithmic-composition-music/generate.py |

## Files

- `random_melody.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/algorithmic-composition-music/random_melody.csv)  
  SHA-256 `31cc5d3ff4c8a863656b88861dab4ea1a8b495e6fab5a7f1d589b5d664e43052`
- `markov_melody.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/algorithmic-composition-music/markov_melody.csv)  
  SHA-256 `2c76458b988d5b088f5b37b0ef1474a078afa82830d5e60c2cee586914e8ac60`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/algorithmic-composition-music/generate.py)  
  SHA-256 `0cf01a05b8d461894b72928ef179631656207aa1c7a0d7ca259697bee7e6136a`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/algorithmic-composition-music/random_melody.csv")
```

## Used by

- Algorithmic Composition and Generative Music (draft)
