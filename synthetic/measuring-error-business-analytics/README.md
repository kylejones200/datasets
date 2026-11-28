# Synthetic data for "Why Measuring Error Matters in Business Analytics and How to Do It"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | regression_example.csv 3 rows x 2 columns; classification_example.csv 5 rows x 3 columns; kpi_control_chart.csv 100 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/why-measuring-error-matters-in-business-analytics-and-how-to-do-it-2ef47d2d5dc1 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/measuring-error-business-analytics/generate.py |

## Files

- `regression_example.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/measuring-error-business-analytics/regression_example.csv)  
  SHA-256 `c2858b477abcb525e1d8afe024834ac158b3eb2a2009d9c5240698fad346fa65`
- `classification_example.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/measuring-error-business-analytics/classification_example.csv)  
  SHA-256 `244e619cc202bdb924e97ddedacc0e962a5a3871c08c7707f4be115ff4a583e9`
- `kpi_control_chart.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/measuring-error-business-analytics/kpi_control_chart.csv)  
  SHA-256 `556f20e159732c2e741452395835a1633a37740d9cff77e6485564cff3a306b6`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/measuring-error-business-analytics/generate.py)  
  SHA-256 `265c89474e38ebaa91ef376e42bc76c7215ca2fde98277e9768ac0e6c10c7555`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/measuring-error-business-analytics/regression_example.csv")
```

## Used by

- [Why Measuring Error Matters in Business Analytics and How to Do It](https://medium.com/@kyle-t-jones/why-measuring-error-matters-in-business-analytics-and-how-to-do-it-2ef47d2d5dc1)
