# Synthetic data for "Modeling Asset Prices with Time Series and Stochastic Processes"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | wiener.csv 1,001 rows x 2 columns; gbm.csv 1,001 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/modeling-asset-prices-with-time-series-and-stochastic-processes-743977631052 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/asset-prices-stochastic-processes/generate.py |

## Files

- `wiener.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/asset-prices-stochastic-processes/wiener.csv)  
  SHA-256 `3daa10f135ed5ce6fb63189f5444847810bd347a49a894e75015c6e2002288a8`
- `gbm.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/asset-prices-stochastic-processes/gbm.csv)  
  SHA-256 `56b49239352cce46ca02a8ad27ffd8f14e166c9a4d5cc9ef6d502d7bbbbba1d1`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/asset-prices-stochastic-processes/generate.py)  
  SHA-256 `f03e470ae7574e1b7be15fc02c79f7ed91c43103180d818b6b31874502e8bb9e`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/asset-prices-stochastic-processes/wiener.csv")
```

## Used by

- [Modeling Asset Prices with Time Series and Stochastic Processes](https://medium.com/@kyle-t-jones/modeling-asset-prices-with-time-series-and-stochastic-processes-743977631052)
