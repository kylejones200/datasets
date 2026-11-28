# FRED macro series used in the forecasting and copula articles

Not hosted here. Download from the original source with `python scripts/fetch.py fred-macro-series`.

| | |
|---|---|
| Coverage | MORTGAGE30US weekly from 1971; FPCPITOTLZGUSA annual from 1960; UNRATE monthly from 1948; RSAFS monthly from 1992 |
| Shape | Two columns per file (observation_date, value) |
| Source | Federal Reserve Bank of St. Louis, FRED (Freddie Mac, World Bank, BLS and Census Bureau series) |
| Source URL | https://fred.stlouisfed.org/ |
| License | Each series keeps its source's terms; FRED terms apply to FRED-hosted copies. Not redistributed here. |
| Refresh | python scripts/fetch.py fred-macro-series |

## Files

- `MORTGAGE30US.csv`
- `FPCPITOTLZGUSA.csv`
- `UNRATE.csv`
- `RSAFS.csv`

## Load

```python
import pandas as pd
pd.read_csv("econ/fred-macro-series/RSAFS.csv", parse_dates=["observation_date"])
```

## Notes

The articles call pandas_datareader DataReader(series, "fred", start, end). FRED revises recent observations. fred.stlouisfed.org timed out from the build environment on 2026-11-27, so no checksums were recorded.

## Used by

- [Copula Methods for Modeling Dependency in Multivariate Time Series in Python with examples from…](https://medium.com/@kyle-t-jones/copula-methods-for-modeling-dependency-in-multivariate-time-series-in-python-with-examples-from-360ebf3d202b)
- [Forecasting Retail Sales with Kolmogorov-Arnold Networks (KANs): Beating ARIMA with Deep Function…](https://medium.com/@kyle-t-jones/forecasting-retail-sales-with-kolmogorov-arnold-networks-kans-beating-arima-with-deep-function-40c3f8d07fb2)
- [Time Series Forecasting for Retail Sales with MLP, ARIMA, KAN, and Chronos in Python](https://medium.com/@kyle-t-jones/time-series-forecasting-for-retail-sales-with-mlp-arima-kan-and-chronos-258abbbf4779)
