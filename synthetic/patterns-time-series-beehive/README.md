# Synthetic data for "Patterns in Time Series for Forecasting"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | beehive.csv 48 rows x 4 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/patterns-in-time-series-for-forecasting-8a0d3ad3b7f5 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/patterns-time-series-beehive/generate.py |

## Files

- `beehive.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/patterns-time-series-beehive/beehive.csv)  
  SHA-256 `2dbc66fd0165a4740e0114ff58b7b970cf152b0c3440e2037ce8f84c6ca74e94`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/patterns-time-series-beehive/generate.py)  
  SHA-256 `5ba4c845786645bd480e75eec4dcd1e133a9b8910a8c057a36af4d833fd2ef06`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/patterns-time-series-beehive/beehive.csv")
```

## Used by

- [Patterns in Time Series for Forecasting](https://medium.com/@kyle-t-jones/patterns-in-time-series-for-forecasting-8a0d3ad3b7f5)
