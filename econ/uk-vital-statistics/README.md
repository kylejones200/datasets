# England and Wales quarterly births, marriages and deaths, 1837 to 1983

Snapshot of the version the articles used. Source not yet documented. Kept so the articles reproduce.

| | |
|---|---|
| Coverage | 1837 Q3 to 1983 Q4, quarterly |
| Shape | 586 rows (Date or Year/Quarter, Births, Marriages, Deaths) |
| Source | Open question. ONS historical vital statistics? |
| License | Open question |
| First committed | 2025-04-28 in kylejones200/time_series |
| Refresh | Static. |

## Files

- `uk_vital_statistics_cleaned.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/uk-vital-statistics/uk_vital_statistics_cleaned.csv)  
  SHA-256 `5f3a28e48647361c75269498653c04fe9c4683b054a63e113c1089f603e00c3d`
- `uk_marriage_unique.xlsx` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/uk-vital-statistics/uk_marriage_unique.xlsx)  
  SHA-256 `a217ff6624c545da18da22e302a744f36499e2aaea3272aa6876993b9655ef7c`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/econ/uk-vital-statistics/uk_vital_statistics_cleaned.csv", parse_dates=["Date"])
```

## Used by

- [Forecast Error Variance Analysis for Time Series using Historical Data of Births in the UK from…](https://medium.com/@kyle-t-jones/forecast-error-variance-analysis-for-time-series-using-historical-data-of-births-in-the-uk-from-a527646a134c)
- [Understanding State Space Models for Time Series Analysis in Python](https://medium.com/@kyle-t-jones/understanding-state-space-models-for-time-series-analysis-in-python-1ceaa48753c2)
