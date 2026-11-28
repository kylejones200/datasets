# Synthetic data for "Portfolio Management in Quant Finance"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | asset_returns.csv 1,000 rows x 4 columns; random_portfolios.csv 1,000 rows x 3 columns; market_asset_returns.csv 1,000 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/portfolio-management-in-quant-finance-e7625cc3fbe9 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/portfolio-management-quant-finance/generate.py |

## Files

- `asset_returns.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/portfolio-management-quant-finance/asset_returns.csv)  
  SHA-256 `2d165b57acefb2147776b36b3ff2a6d72679b5dfc242487243c16102bed34dd3`
- `random_portfolios.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/portfolio-management-quant-finance/random_portfolios.csv)  
  SHA-256 `4c146dd318c100ca4634d4b1fdede712500c659f8ab643fcd5ebb4c093d58295`
- `market_asset_returns.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/portfolio-management-quant-finance/market_asset_returns.csv)  
  SHA-256 `becaf0ff3819895d3d3b957bb8251e98c3fd03406b4fc39ca3fc8726f247b76e`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/portfolio-management-quant-finance/generate.py)  
  SHA-256 `1caaf0383fcf67257424d93c6725773923c6b862d500e8bf3248c75e05a0e64c`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/portfolio-management-quant-finance/asset_returns.csv")
```

## Used by

- [Portfolio Management in Quant Finance](https://medium.com/@kyle-t-jones/portfolio-management-in-quant-finance-e7625cc3fbe9)
