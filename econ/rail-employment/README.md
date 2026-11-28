# U.S. rail transportation employment, 2x2 factorial extract

Files are in this folder.

| | |
|---|---|
| Coverage | Selected winter and summer months, 2007 to 2021 |
| Shape | 24 rows, 6 per Season x Period cell |
| Source | Open question. BLS Current Employment Statistics, rail transportation? |
| License | Open question |
| Refresh | Open question |

## Files

- `rail_factorial_data.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/rail-employment/rail_factorial_data.csv)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/econ/rail-employment/rail_factorial_data.csv", index_col=0, parse_dates=["Date"])
```

## Used by

- [Factorial Designs for Causal Inference in Econometric Analysis of Public Policy](https://medium.com/@kyle-t-jones/factorial-designs-for-causal-inference-in-econometric-analysis-of-public-policy-ef978b229bc9)
