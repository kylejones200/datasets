# Synthetic data for "Getting Started with Itô's Lemma for Stochastic Finance"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | gbm.csv 1,001 rows x 3 columns; ou.csv 1,001 rows x 2 columns; standard_normals.csv 10,000 rows x 1 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/getting-started-with-it%C3%B4s-lemma-for-stochastic-finance-6f2bd5202565 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/ito-lemma-stochastic-finance/generate.py |

## Files

- `gbm.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ito-lemma-stochastic-finance/gbm.csv)  
  SHA-256 `5995ea381cea190890776dd148650a054032abdc488ba645556e57af31c539d6`
- `ou.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ito-lemma-stochastic-finance/ou.csv)  
  SHA-256 `f6e010887b608469ac6d78bfdf990c20f946c4db343424aadcdc40c0a8690ed7`
- `standard_normals.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ito-lemma-stochastic-finance/standard_normals.csv)  
  SHA-256 `93e4f8112dc688b99dfc5f128cabc3c3c3d22fe2e0cc3fbcc968ec6d9d17e085`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ito-lemma-stochastic-finance/generate.py)  
  SHA-256 `a4d88c38779bef9def97877c8041f6afb34753de9f0ddcefe4e9991295a19e9d`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ito-lemma-stochastic-finance/gbm.csv")
```

## Used by

- [Getting Started with Itô’s Lemma for Stochastic Finance](https://medium.com/@kyle-t-jones/getting-started-with-it%C3%B4s-lemma-for-stochastic-finance-6f2bd5202565)
