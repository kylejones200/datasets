# Synthetic data for "Time Series Classification in Financial Markets with Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | synthetic_ohlcv.csv 3,000 rows x 7 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/time-series-classification-in-financial-markets-with-python-409e0ff825bb |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/time-series-classification-markets/generate.py |

## Files

- `synthetic_ohlcv.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-classification-markets/synthetic_ohlcv.csv)  
  SHA-256 `70b9540c99b7f908e42916c4cb602da853bda7fa9b6b482a5909c9c6ce59672d`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-classification-markets/generate.py)  
  SHA-256 `1aa48ec1b068f87d81db825cdbbc4d6dba849ed41c677a6109649e1e66ed6bdc`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-classification-markets/synthetic_ohlcv.csv")
```

## Used by

- [Time Series Classification in Financial Markets with Python](https://medium.com/@kyle-t-jones/time-series-classification-in-financial-markets-with-python-409e0ff825bb)
