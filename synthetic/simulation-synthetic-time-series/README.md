# Synthetic data for "Simulation and synthetic data in Time Series"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | simulated_series.csv 500 rows x 6 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/simulation-and-synthetic-data-in-time-series-950f1582a2a2 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/simulation-synthetic-time-series/generate.py |

## Files

- `simulated_series.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/simulation-synthetic-time-series/simulated_series.csv)  
  SHA-256 `58f8c53d978b40b93c1014ac58ae6beb9ed6907df591eebba04953c2eaa91b18`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/simulation-synthetic-time-series/generate.py)  
  SHA-256 `5cb462803437f48c040cebe8e56e20261afe4b83fec72a2b44be01a4c21e5b8a`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/simulation-synthetic-time-series/simulated_series.csv")
```

## Used by

- [Simulation and synthetic data in Time Series](https://medium.com/@kyle-t-jones/simulation-and-synthetic-data-in-time-series-950f1582a2a2)
