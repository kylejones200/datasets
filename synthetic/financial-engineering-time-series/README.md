# Synthetic data for "Financial Engineering and Time Series Analytics"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | prices.csv 6 rows x 2 columns; lstm_random_inputs.csv 100 rows x 11 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/financial-engineering-and-time-series-analytics-560f024db271 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/financial-engineering-time-series/generate.py |

## Files

- `prices.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/financial-engineering-time-series/prices.csv)  
  SHA-256 `b58de078f7e964d7ec307b858ce28b0b52b43c9e0289161c7c2c7918700762e3`
- `lstm_random_inputs.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/financial-engineering-time-series/lstm_random_inputs.csv)  
  SHA-256 `8068d7bcbd8f3565675e8ecaf149288efc372f5fe0b950e1f926c152c1497abf`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/financial-engineering-time-series/generate.py)  
  SHA-256 `b11a27494371bdba33becc7b69db4b9f2d8c60e56dcd4910999bd7ab9c3d0039`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/financial-engineering-time-series/prices.csv")
```

## Used by

- [Financial Engineering and Time Series Analytics](https://medium.com/@kyle-t-jones/financial-engineering-and-time-series-analytics-560f024db271)
