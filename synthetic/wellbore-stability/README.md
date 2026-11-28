# Synthetic data for "Wellbore Stability Analysis with Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | density_log.csv 400 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/wellbore-stability-analysis-with-python-819e8f79dea5 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/wellbore-stability/generate.py |

## Files

- `density_log.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/wellbore-stability/density_log.csv)  
  SHA-256 `4beb22a4781be3ef68baef68a9cd377758d02a611c8ca462142fa7ba219b91dc`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/wellbore-stability/generate.py)  
  SHA-256 `f7ad5fe2b01ad70c26756daf21a33f771f1f38d9019b22d9a2d11950f6119c11`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/wellbore-stability/density_log.csv")
```

## Used by

- [Wellbore Stability Analysis with Python](https://medium.com/@kyle-t-jones/wellbore-stability-analysis-with-python-819e8f79dea5)
