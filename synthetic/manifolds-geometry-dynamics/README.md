# Synthetic data for "Manifolds and the Geometry of Dynamics for Time Series Analysis"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | lorenz.csv 10,000 rows x 4 columns; ccm_pair.csv 1,000 rows x 3 columns; stock_bond.csv 1,000 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/manifolds-and-the-geometry-of-dynamics-for-time-series-analysis-48886b60126d |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/manifolds-geometry-dynamics/generate.py |

## Files

- `lorenz.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/manifolds-geometry-dynamics/lorenz.csv)  
  SHA-256 `021bb82fb450846778faf32380796e49d5176ce542e1c69519810cb4f255bd52`
- `ccm_pair.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/manifolds-geometry-dynamics/ccm_pair.csv)  
  SHA-256 `479b2d083e4b64b3b6ebea1c001cd9a48045f6b4aebac477b69f72e24e596306`
- `stock_bond.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/manifolds-geometry-dynamics/stock_bond.csv)  
  SHA-256 `7f70eef9fc4e7de5740863fc547e0f6ad42f1229e538c0612ad7d84b3c2779c5`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/manifolds-geometry-dynamics/generate.py)  
  SHA-256 `23efc4d909206a3cfda18d531c6b22bf30de7ee39e361fab84d7da981702be36`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/manifolds-geometry-dynamics/lorenz.csv")
```

## Used by

- [Manifolds and the Geometry of Dynamics for Time Series Analysis](https://medium.com/@kyle-t-jones/manifolds-and-the-geometry-of-dynamics-for-time-series-analysis-48886b60126d)
