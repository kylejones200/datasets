# Synthetic data for "Data Quality Assessment and Preprocessing for Time Series"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | irregular_series_with_issues.csv 348 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/data-quality-assessment-and-preprocessing-for-time-series-59af0a237dc7 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/data-quality-time-series/generate.py |

## Files

- `irregular_series_with_issues.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/data-quality-time-series/irregular_series_with_issues.csv)  
  SHA-256 `6f763a7c87472660be124f4624e18ee7edc9b3da07977d0cf09f0d77ebb84a3c`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/data-quality-time-series/generate.py)  
  SHA-256 `39a40bc2b66f7c402e60fa74e42b36da63b048c07b8b4c7c4e059dbdf954a11e`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/data-quality-time-series/irregular_series_with_issues.csv")
```

## Used by

- [Data Quality Assessment and Preprocessing for Time Series](https://medium.com/@kyle-t-jones/data-quality-assessment-and-preprocessing-for-time-series-59af0a237dc7)
