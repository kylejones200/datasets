# Amtrak annual ridership by station

Snapshot of the version the articles used. Source not yet documented. Kept so the articles reproduce.

| | |
|---|---|
| Coverage | 2005 to 2022, annual |
| Shape | 9,244 rows (State, Station, Year, Ridership) |
| Source | Open question. Amtrak state fact sheets? |
| License | Open question |
| First committed | 2025-04-19 in kylejones200/time_series |
| Refresh | Open question |

## Files

- `amtrak_ridership_time_series_data.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/amtrak-ridership/amtrak_ridership_time_series_data.csv)  
  SHA-256 `c5321401230e8fc69e955ab22c17ff97a74d17270c10122a6f23e1ad73703ea1`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/econ/amtrak-ridership/amtrak_ridership_time_series_data.csv")
```

## Notes

Also served at kylejones200/time_series/main/data/amtrak_ridership_time_series_data.csv for existing article links.

## Used by

- [Finding Hidden Patterns in Amtrak Ridership with Dynamic Time Warping](https://medium.com/@kyle-t-jones/finding-hidden-patterns-in-amtrak-ridership-with-dynamic-time-warping-51c6bec0608e)
- [Fixed Effects Time Series Modeling with Panel OLS: Region × COVID Interaction in Amtrak Ridership](https://medium.com/@kyle-t-jones/fixed-effects-time-series-modeling-with-panel-ols-region-covid-interaction-in-amtrak-ridership-90d66a58fe44)
- [Regression Discontinuity Analysis on COVID’s Affect on Amtrak Commuting](https://medium.com/@kyle-t-jones/regression-discontinuity-analysis-on-covids-affect-on-amtrak-commuting-7c13caea41ff)
