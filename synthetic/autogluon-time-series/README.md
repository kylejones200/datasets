# Synthetic data for "AutoGluon for Time Series Forecasting in Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | seasonal_sales_three_items.csv 108 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/autogluon-for-time-series-forecasting-in-python-1db0f24faa6c |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/autogluon-time-series/generate.py |

## Files

- `seasonal_sales_three_items.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/autogluon-time-series/seasonal_sales_three_items.csv)  
  SHA-256 `7d798df9e193e049851652d354bfe0cc8e3ca10380dbf339bdc46c22a78ed0dc`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/autogluon-time-series/generate.py)  
  SHA-256 `875f1f1d4a005dd5ba8d19f9f2a39eff4747193e666d1a6d10567fd8af6207be`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/autogluon-time-series/seasonal_sales_three_items.csv")
```

## Used by

- [AutoGluon for Time Series Forecasting in Python](https://medium.com/@kyle-t-jones/autogluon-for-time-series-forecasting-in-python-1db0f24faa6c)
