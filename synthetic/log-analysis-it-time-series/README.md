# Synthetic data for "Log Analysis Using Time Series for IT Professionals"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | logs.csv 2 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/log-analysis-it-time-series/generate.py |

## Files

- `logs.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/log-analysis-it-time-series/logs.csv)  
  SHA-256 `6072752983e49a18675f0431f1ec76561aa3912f2439899d269276f551010ebb`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/log-analysis-it-time-series/generate.py)  
  SHA-256 `0308fc9d3d80dac9d21607c342659ca4bfb95197acd2ae578a27b866af0dd39b`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/log-analysis-it-time-series/logs.csv")
```

## Used by

- Log Analysis Using Time Series for IT Professionals (draft)
