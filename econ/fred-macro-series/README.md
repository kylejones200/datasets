# FRED macro series used in the forecasting and copula articles

Not hosted here. Download from the original source with `python scripts/fetch.py fred-macro-series`.

| | |
|---|---|
| Coverage | As downloaded 2026-11-27. MORTGAGE30US weekly 1971-04-02 to 2026-11-25; FPCPITOTLZGUSA annual 1960 to 2024; UNRATE monthly 1948-01 to 2026-10; RSAFS monthly 1992-01 to 2026-10 |
| Shape | Two columns per file (observation_date, value) |
| Source | Federal Reserve Bank of St. Louis, FRED (Freddie Mac, World Bank, BLS and Census Bureau series) |
| Source URL | https://fred.stlouisfed.org/ |
| License | Each series keeps its source's terms; FRED terms apply to FRED-hosted copies. Not redistributed here. |
| Refresh | python scripts/fetch.py fred-macro-series |

## Files

- `MORTGAGE30US.csv`  
  SHA-256 `8a730e8c57d36088f47bd71070fba6dc036d4ae359f7627886c339eb40f08123`
- `FPCPITOTLZGUSA.csv`  
  SHA-256 `bc818be6c2e4653e6e3acb7ddb20fd483871ee63ad50e9c04d7ac02e67f88924`
- `UNRATE.csv`  
  SHA-256 `fb669461abc34e00324b940be6bad1c7f89117652f28587196a7b8bf4a9f56a1`
- `RSAFS.csv`  
  SHA-256 `11a3814ee337c3a62451392eae730c95a2318905d6d35c940500f504db76041c`

## Load

```python
import pandas as pd
pd.read_csv("econ/fred-macro-series/RSAFS.csv", parse_dates=["observation_date"])
```

## Notes

The articles call pandas_datareader DataReader(series, "fred", start, end). FRED revises recent observations and appends new ones, so fetch.py will report a change after the next release. Checksums are from the 2026-11-27 download; the versions the articles ran against were not kept.

## Used by

- [Copula Methods for Modeling Dependency in Multivariate Time Series in Python with examples from…](https://medium.com/@kyle-t-jones/copula-methods-for-modeling-dependency-in-multivariate-time-series-in-python-with-examples-from-360ebf3d202b)
- [Forecasting Retail Sales with Kolmogorov-Arnold Networks (KANs): Beating ARIMA with Deep Function…](https://medium.com/@kyle-t-jones/forecasting-retail-sales-with-kolmogorov-arnold-networks-kans-beating-arima-with-deep-function-40c3f8d07fb2)
- [Time Series Forecasting for Retail Sales with MLP, ARIMA, KAN, and Chronos in Python](https://medium.com/@kyle-t-jones/time-series-forecasting-for-retail-sales-with-mlp-arima-kan-and-chronos-258abbbf4779)
