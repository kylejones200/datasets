# Synthetic data for "Forecasting Ore Grade Variability with Open Geochemistry and Machine Learning"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | geochemistry_samples.csv 250 rows x 10 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/forecasting-ore-grade-variability-with-open-geochemistry-and-machine-learning-e9b08c45f9af |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/ore-grade-open-geochemistry/generate.py |

## Files

- `geochemistry_samples.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ore-grade-open-geochemistry/geochemistry_samples.csv)  
  SHA-256 `630388be5691ee2b612d0891e69e801d0a222a09adbe117d6e89fabe34a86687`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ore-grade-open-geochemistry/generate.py)  
  SHA-256 `f1ae79fdc577d5dff7f56e614609cce30d281cab343a2b958cb199230cc61ca1`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ore-grade-open-geochemistry/geochemistry_samples.csv")
```

## Used by

- [Forecasting Ore Grade Variability with Open Geochemistry and Machine Learning](https://medium.com/@kyle-t-jones/forecasting-ore-grade-variability-with-open-geochemistry-and-machine-learning-e9b08c45f9af)
