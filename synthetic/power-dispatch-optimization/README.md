# Synthetic data for "Power Generation Dispatch Optimization: Balancing Profit, Reliability, and Sustainability"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | generation_sources.csv 5 rows x 12 columns; demand_profile.csv 24 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/power-generation-dispatch-optimization-balancing-profit-reliability-and-sustainability-c3d47668a4c2 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/power-dispatch-optimization/generate.py |

## Files

- `generation_sources.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-dispatch-optimization/generation_sources.csv)  
  SHA-256 `2c347ac821aa3d4535e443e785d26b83191f70cc53bbf997dedd72ebd2fb901b`
- `demand_profile.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-dispatch-optimization/demand_profile.csv)  
  SHA-256 `c9039f4858fa4c57d747bf909267dfda87bc1a1f1d4b5d17e8cbd786924639a3`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-dispatch-optimization/generate.py)  
  SHA-256 `6386801556281647439c534647552c60c1729d9fa91668113c821b24507eccc1`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-dispatch-optimization/generation_sources.csv")
```

## Used by

- [Power Generation Dispatch Optimization: Balancing Profit, Reliability, and Sustainability](https://medium.com/@kyle-t-jones/power-generation-dispatch-optimization-balancing-profit-reliability-and-sustainability-c3d47668a4c2)
