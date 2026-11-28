# Synthetic data for "Forecasting in the Real World: Moving From Opinions to Data"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | series.csv 100 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/forecasting-in-the-real-world-moving-from-opinions-to-data-2ebc24c98bbc |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/forecasting-opinions-to-data/generate.py |

## Files

- `series.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/forecasting-opinions-to-data/series.csv)  
  SHA-256 `5209867b6864514c67af61c511cb1cb1aaa4d8c7a45c93f4b41d6ee2268534f7`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/forecasting-opinions-to-data/generate.py)  
  SHA-256 `934abea87bac00a741d9ee9fc29a1390b930d6825669a2a75168d506929bdf2f`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/forecasting-opinions-to-data/series.csv")
```

## Used by

- [Forecasting in the Real World: Moving From Opinions to Data](https://medium.com/@kyle-t-jones/forecasting-in-the-real-world-moving-from-opinions-to-data-2ebc24c98bbc)
