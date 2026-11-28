# U.S. rail transportation employment, 2x2 factorial extract

Built from sources, so there is no upstream file to link to. A 24-row extract built for the factorial article.

| | |
|---|---|
| Coverage | Selected winter and summer months, 2007 to 2021 |
| Shape | 24 rows, 6 per Season x Period cell |
| Source | Open question. BLS Current Employment Statistics, rail transportation? |
| License | Open question |
| First committed | 2025-04-23 in kylejones200/time_series |
| Refresh | Open question |

## Files

- `rail_factorial_data.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/rail-employment/rail_factorial_data.csv)  
  SHA-256 `942f2903407df75ae3f9c62f1e0c7c5ef3d29bade2e8e2bae2d0bbf2f684f010`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/econ/rail-employment/rail_factorial_data.csv", index_col=0, parse_dates=["Date"])
```

## Used by

- [Factorial Designs for Causal Inference in Econometric Analysis of Public Policy](https://medium.com/@kyle-t-jones/factorial-designs-for-causal-inference-in-econometric-analysis-of-public-policy-ef978b229bc9)
