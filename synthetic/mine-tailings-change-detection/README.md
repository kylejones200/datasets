# Synthetic data for "Change Detection with Satellite Monitoring for Mine Tailings using Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | sentinel2_like_observations.csv 119 rows x 13 columns; insar_displacement.csv 60 rows x 4 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/change-detection-with-satellite-monitorin-for-mine-tailings-using-python-fe9415b09bd8 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/mine-tailings-change-detection/generate.py |

## Files

- `sentinel2_like_observations.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-tailings-change-detection/sentinel2_like_observations.csv)  
  SHA-256 `e7745eaa1902862057d63afeb59d58b5a94d28822029085b75bbc45c9d0c24f9`
- `insar_displacement.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-tailings-change-detection/insar_displacement.csv)  
  SHA-256 `7ae7290ee4dd392127de54b86eebd3b6e505dd871d4bce25fe03f0f270f1d148`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-tailings-change-detection/generate.py)  
  SHA-256 `141d97f6e119eb7029d7b0f01f4ba173a516540042d40253aa9309926675460b`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-tailings-change-detection/sentinel2_like_observations.csv")
```

## Used by

- [Change Detection with Satellite Monitoring for Mine Tailings using Python](https://medium.com/@kyle-t-jones/change-detection-with-satellite-monitorin-for-mine-tailings-using-python-fe9415b09bd8)
