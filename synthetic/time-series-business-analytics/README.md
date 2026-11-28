# Synthetic data for "Time Series for Business Analytics with Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | sales_data.csv 4 rows x 2 columns; beehive.csv 48 rows x 4 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/time-series-for-business-analytics-with-python-a92b30eecf62 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/time-series-business-analytics/generate.py |

## Files

- `sales_data.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-business-analytics/sales_data.csv)  
  SHA-256 `08b5509413f849a573b004420853e89f61bc65c380139b0311ea9f0e6adaa7c3`
- `beehive.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-business-analytics/beehive.csv)  
  SHA-256 `2dbc66fd0165a4740e0114ff58b7b970cf152b0c3440e2037ce8f84c6ca74e94`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-business-analytics/generate.py)  
  SHA-256 `4e023ff3b530e636d1854fbd107b6f692fb17c1e5abb953fc01d897741d27903`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-business-analytics/sales_data.csv")
```

## Used by

- [Time Series for Business Analytics with Python](https://medium.com/@kyle-t-jones/time-series-for-business-analytics-with-python-a92b30eecf62)
