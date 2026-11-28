# Synthetic data for "Histograms in Econometric Analysis"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | incomes.csv 1,000 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/histograms-in-econometric-analysis-3c352e011f4e |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/histograms-econometrics/generate.py |

## Files

- `incomes.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/histograms-econometrics/incomes.csv)  
  SHA-256 `9e8e3c41ac4db58197b8710478c327a0ca49ae029615ba5e6d77f6bf49334ce1`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/histograms-econometrics/generate.py)  
  SHA-256 `a81bb328eb214ad57e50f8a9d2652f379f828e0ac78b7f66aef12ae14d404898`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/histograms-econometrics/incomes.csv")
```

## Used by

- [Histograms in Econometric Analysis](https://medium.com/@kyle-t-jones/histograms-in-econometric-analysis-3c352e011f4e)
