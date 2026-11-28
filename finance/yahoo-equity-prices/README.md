# S&P 500 index (^GSPC) 2000 to 2024 and Tesla (TSLA) five-year daily prices

Not hosted here. Download from the original source with `python scripts/fetch.py yahoo-equity-prices`.

| | |
|---|---|
| Coverage | ^GSPC 2000-01-03 to 2024-12-31 (6,289 days); TSLA the five years before the download date (2021-11-29 to 2026-11-27 in the 2026-11-27 download) |
| Shape | Date, Adj Close, Close, High, Low, Open, Volume |
| Source | Yahoo Finance via yfinance |
| Source URL | https://finance.yahoo.com/ |
| License | Yahoo Finance terms restrict redistribution. Not redistributed here. |
| Refresh | python scripts/fetch.py yahoo-equity-prices |

## Files

- `GSPC_2000_2025.csv`  
  SHA-256 `2da639cffe50be1fa80168aa718d5af3062eef30e84186cdd18c2a1f47d0b1ff`
- `TSLA_5y.csv`  
  SHA-256 `6ccb1e74d85888c4cf17a7dc4f6e86bec69e85c19072d7d9a0d46038777f51d4`

## Load

```python
import pandas as pd
pd.read_csv("finance/yahoo-equity-prices/GSPC_2000_2025.csv", parse_dates=["Date"])
```

## Notes

The Monte Carlo article calls yf.download("TSLA", period="5y"), a window that moves with the run date, so its numbers cannot be reproduced exactly, and TSLA_5y.csv will differ on every download. Yahoo also revises adjusted prices after dividends and splits, so GSPC_2000_2025.csv can change too.

## Used by

- [Copula Methods for Modeling Dependency in Multivariate Time Series in Python with examples from…](https://medium.com/@kyle-t-jones/copula-methods-for-modeling-dependency-in-multivariate-time-series-in-python-with-examples-from-360ebf3d202b)
- [Monte Carlo simulation using Black-Scholes for stock price in Python](https://medium.com/@kyle-t-jones/monte-carlo-simulation-using-black-scholes-for-stock-price-in-python-808574935473)
