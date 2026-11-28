# Synthetic data for "Machine Learning in Power and Utilities"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | daily_load.csv 365 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/machine-learning-in-power-and-utilities-8a5aa9aa3341 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/ml-power-utilities-intro/generate.py |

## Files

- `daily_load.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-power-utilities-intro/daily_load.csv)  
  SHA-256 `f1ebe92caba843861643239d31b39e44b0b4db20187a0a68a9f6ccc5e2accdb6`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-power-utilities-intro/generate.py)  
  SHA-256 `880a76a5f1f5a9853d8bab194fbccf14c5c94102d3ee70181e449f2c249b710b`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-power-utilities-intro/daily_load.csv")
```

## Used by

- [Machine Learning in Power and Utilities](https://medium.com/@kyle-t-jones/machine-learning-in-power-and-utilities-8a5aa9aa3341)
