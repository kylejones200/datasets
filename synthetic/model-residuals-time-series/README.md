# Synthetic data for "Model Residuals in Time Series Analysis"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | actual_predicted.csv 100 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/model-residuals-in-time-series-analysis-66ad7aed30f9 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/model-residuals-time-series/generate.py |

## Files

- `actual_predicted.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/model-residuals-time-series/actual_predicted.csv)  
  SHA-256 `f73912005687c160c05cbb1ebbf6b01fa93d7a1b8d3dde3803d1ddc437d29153`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/model-residuals-time-series/generate.py)  
  SHA-256 `88dc592d63f350f94de17022d0478a161490455cb2602651427d70281a195f4a`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/model-residuals-time-series/actual_predicted.csv")
```

## Used by

- [Model Residuals in Time Series Analysis](https://medium.com/@kyle-t-jones/model-residuals-in-time-series-analysis-66ad7aed30f9)
