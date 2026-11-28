# Synthetic data for "Ethical and Philosophical Considerations"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | melodies_compared.csv 4 rows x 2 columns; folk_melody.csv 8 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/ethics-generative-music/generate.py |

## Files

- `melodies_compared.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ethics-generative-music/melodies_compared.csv)  
  SHA-256 `d61f8dc15a65cc6fce1623ab50b03dd4ee6f2247ceccdfd0b1c330c91f2f9640`
- `folk_melody.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ethics-generative-music/folk_melody.csv)  
  SHA-256 `6855efbb6df4890d64720b5be5a731c29c7e4a678cee0fb525525bf303f79374`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ethics-generative-music/generate.py)  
  SHA-256 `e3ceb3327e3e54376692b8af124bd8ed2b6a61141be2eaffa973b14a48037229`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ethics-generative-music/melodies_compared.csv")
```

## Used by

- Ethical and Philosophical Considerations (draft)
