# NASA GISTEMP v4 global land-ocean temperature anomalies, monthly

Not hosted here. Download from the original source with `python scripts/fetch.py nasa-gistemp-global`.

| | |
|---|---|
| Coverage | 1880 to Oct 2026 as downloaded 2026-11-27, monthly |
| Shape | 148 rows (Year, Jan..Dec, J-D, D-N, DJF, MAM, JJA, SON); a title line precedes the header |
| Source | NASA Goddard Institute for Space Studies, GISTEMP v4 |
| Source URL | https://data.giss.nasa.gov/gistemp/ |
| License | U.S. government work, public domain |
| Refresh | python scripts/fetch.py nasa-gistemp-global |

## Files

- `GLB.Ts+dSST.csv`  
  SHA-256 `a7b1939db2e7e484c798e925e0f07f8184356c52ac0e7ce264adcd0f25e81253`

## Load

```python
import pandas as pd
pd.read_csv("analytics/nasa-gistemp-global/GLB.Ts+dSST.csv", skiprows=1)
```

## Notes

GISS appends a month and revises earlier anomalies with every release, so fetch.py will report a change after the next update. The version the article ran against was not kept.

## Used by

- [Transforming Non-Stationary Time Series with Differencing](https://medium.com/@kyle-t-jones/transforming-non-stationary-time-series-with-differencing-472d69af53fd)
