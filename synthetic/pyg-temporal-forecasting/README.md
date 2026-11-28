# Synthetic data for "Time Series Forecasting with PyG Temporal in Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | node_features.csv 20 rows x 6 columns; edge_weights.csv 20 rows x 21 columns |
| Source | Article code, copied verbatim from the Medium export |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/pyg-temporal-forecasting/generate.py |

## Files

- `node_features.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pyg-temporal-forecasting/node_features.csv)  
  SHA-256 `b0328c39ed0de236ee0c202768a392e1c6522f10c43d5b3d80b92ff46b9175d1`
- `edge_weights.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pyg-temporal-forecasting/edge_weights.csv)  
  SHA-256 `258979ceb9282078fa6524b7b1952d37d91c3980e1b75e8438a2afd9f8565058`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pyg-temporal-forecasting/generate.py)  
  SHA-256 `0637010f474345bb9c9b69d11b648bf22311d93e8b54a6a8f44d479eec4e328b`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pyg-temporal-forecasting/node_features.csv")
```

## Used by

- Time Series Forecasting with PyG Temporal in Python (draft)
