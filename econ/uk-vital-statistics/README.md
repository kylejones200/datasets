# England and Wales quarterly births, marriages and deaths, 1837 to 1983

Files are in this folder.

| | |
|---|---|
| Coverage | 1837 Q3 to 1983 Q4, quarterly |
| Shape | 586 rows (Date or Year/Quarter, Births, Marriages, Deaths) |
| Source | Open question. ONS historical vital statistics? |
| License | Open question |
| Refresh | Static. |

## Files

- `uk_vital_statistics_cleaned.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/uk-vital-statistics/uk_vital_statistics_cleaned.csv)
- `uk_marriage_unique.xlsx` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/uk-vital-statistics/uk_marriage_unique.xlsx)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/econ/uk-vital-statistics/uk_vital_statistics_cleaned.csv", parse_dates=["Date"])
```

## Used by

- [Forecast Error Variance Analysis for Time Series using Historical Data of Births in the UK from…](https://medium.com/@kyle-t-jones/forecast-error-variance-analysis-for-time-series-using-historical-data-of-births-in-the-uk-from-a527646a134c)
- [Understanding State Space Models for Time Series Analysis in Python](https://medium.com/@kyle-t-jones/understanding-state-space-models-for-time-series-analysis-in-python-1ceaa48753c2)
