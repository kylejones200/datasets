# Synthetic data for "Forecasting Facilities Demand using Time Series Analysis for Return-to-Office Policies"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | badge_events.csv 180,104 rows x 5 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/forecasting-facilities-demand-using-time-series-analysis-for-return-to-office-policies-c388bd664e98 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/facilities-demand-return-to-office/generate.py |

## Files

- `badge_events.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/facilities-demand-return-to-office/badge_events.csv)  
  SHA-256 `c6b8113b4bed4f923ec26b80b341e230a171a4ec7f37bc54f56b216ace91f10a`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/facilities-demand-return-to-office/generate.py)  
  SHA-256 `9bbabbbaeadf7fdcb5060388c186f08e772b7dd2d377b6da71e0c065551e9caa`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/facilities-demand-return-to-office/badge_events.csv")
```

## Used by

- [Forecasting Facilities Demand using Time Series Analysis for Return-to-Office Policies](https://medium.com/@kyle-t-jones/forecasting-facilities-demand-using-time-series-analysis-for-return-to-office-policies-c388bd664e98)
