# Synthetic data for "Statistical Process Control (SPC) with Time Series Analytics"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | process_values.csv 100 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/statistical-process-control-spc-with-time-series-analytics-a65b06661dc2 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/spc-time-series/generate.py |

## Files

- `process_values.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/spc-time-series/process_values.csv)  
  SHA-256 `8b74e9d56df2385c01ba007bc17b6a5924ea238d991d9527c2b4d5cda9bc0f5b`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/spc-time-series/generate.py)  
  SHA-256 `9a8a115c77553bed1341531f1545ca8e678ea6ed671a16303ca33a1daed22b67`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/spc-time-series/process_values.csv")
```

## Used by

- [Statistical Process Control (SPC) with Time Series Analytics](https://medium.com/@kyle-t-jones/statistical-process-control-spc-with-time-series-analytics-a65b06661dc2)
