# Synthetic data for "Martingales in Quantitative Finance"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | binomial_path.csv 51 rows x 2 columns; exponential_martingale.csv 1,001 rows x 3 columns; girsanov.csv 1,001 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/martingales-in-quantitative-finance-2edba81c22a5 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/martingales-quant-finance/generate.py |

## Files

- `binomial_path.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/martingales-quant-finance/binomial_path.csv)  
  SHA-256 `ffee578807eebf11966836010aac5134f315710428b8edc0b5e41afe17e1f9b3`
- `exponential_martingale.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/martingales-quant-finance/exponential_martingale.csv)  
  SHA-256 `0c9d5ac24fb4cc464bf83952c64235a8e0563f390e3bb0534df5346be2a04cec`
- `girsanov.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/martingales-quant-finance/girsanov.csv)  
  SHA-256 `cd8202611a2c25c5c188cc8670b08f43d08f79e5025f296c3154f6126bfa51ae`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/martingales-quant-finance/generate.py)  
  SHA-256 `6156cadb625660454654ebd57902b4785d2304bb5b63bfd985f5d6c739d68d77`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/martingales-quant-finance/binomial_path.csv")
```

## Used by

- [Martingales in Quantitative Finance](https://medium.com/@kyle-t-jones/martingales-in-quantitative-finance-2edba81c22a5)
