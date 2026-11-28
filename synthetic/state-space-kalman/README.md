# Synthetic data for "State Space Models and Kalman Filtering for Time Series Analysis"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | trajectory.csv 100 rows x 4 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/state-space-models-and-kalman-filtering-for-time-series-analysis-df404ad4cc2b |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/state-space-kalman/generate.py |

## Files

- `trajectory.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/state-space-kalman/trajectory.csv)  
  SHA-256 `c276a724cecbd18139cd37a88e3f8b9b31fabd661724cb14305f0d15c6f4d63b`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/state-space-kalman/generate.py)  
  SHA-256 `0b1a2dce56952f49fead663df03584b37a57f86b75933590b4cc99b712682ccd`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/state-space-kalman/trajectory.csv")
```

## Used by

- [State Space Models and Kalman Filtering for Time Series Analysis](https://medium.com/@kyle-t-jones/state-space-models-and-kalman-filtering-for-time-series-analysis-df404ad4cc2b)
