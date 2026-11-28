# SILSO monthly mean total sunspot number, version 2.0

Not hosted here. Download from the original source with `python scripts/fetch.py silso-sunspots-monthly`.

| | |
|---|---|
| Coverage | Jan 1749 to Oct 2026 as downloaded 2026-11-27, monthly |
| Shape | 3,334 rows, semicolon-separated, no header (year; month; decimal date; sunspot number; std dev; observations; definitive flag) |
| Source | WDC-SILSO, Royal Observatory of Belgium, Brussels |
| Source URL | https://www.sidc.be/SILSO/datafiles |
| License | CC BY-NC 4.0 (SILSO data terms) |
| Refresh | python scripts/fetch.py silso-sunspots-monthly |

## Files

- `SN_m_tot_V2.0.csv`  
  SHA-256 `1cf8a1f6f28ff9ee479783d72fa323eb70a824056450ccf60d0152fa28abd72f`

## Load

```python
import pandas as pd
pd.read_csv("analytics/silso-sunspots-monthly/SN_m_tot_V2.0.csv", sep=";", header=None)
```

## Notes

SILSO adds a month each month and flags recent values provisional until they become definitive, so the file changes. The version the articles used was not kept.

## Used by

- [Bayesian Time Series Forecasting using Orbit-ML and Prophet in Python](https://medium.com/@kyle-t-jones/bayesian-time-series-forecasting-using-orbin-ml-and-prophet-in-python-181077b3b388)
- [Predicting Sunspots with ARIMA, Theta, and TBATS in DARTS with Python](https://medium.com/@kyle-t-jones/predicting-sunspots-with-arima-theta-and-tbats-in-darts-with-python-bdbb117ae411)
