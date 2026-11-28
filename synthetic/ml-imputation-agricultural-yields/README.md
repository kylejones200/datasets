# Synthetic data for "Maximum Likelihood Imputation for Missing Time Series in Agricultural Economics"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | yields.csv 20 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/maximum-likelihood-imputation-for-missing-time-series-in-agricultural-economics-bca8cf727185 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/ml-imputation-agricultural-yields/generate.py |

## Files

- `yields.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-imputation-agricultural-yields/yields.csv)  
  SHA-256 `6b8ea507d661dbe47ed13c4f440196d28cc5e0b9c5ca3cd5abbed06b540d7f02`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-imputation-agricultural-yields/generate.py)  
  SHA-256 `f0bdc4bc8ad35168cfdf7a23f9cc841a7a492b71f4df71798432f60d52a20939`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-imputation-agricultural-yields/yields.csv")
```

## Used by

- [Maximum Likelihood Imputation for Missing Time Series in Agricultural Economics](https://medium.com/@kyle-t-jones/maximum-likelihood-imputation-for-missing-time-series-in-agricultural-economics-bca8cf727185)
