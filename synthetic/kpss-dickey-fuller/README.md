# Synthetic data for "Testing Time Series Stationarity with KPSS and Dickey-Fuller"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | stationary_vs_random_walk.csv 500 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/testing-time-series-stationarity-with-kpss-and-dickey-fuller-42fbee097d37 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/kpss-dickey-fuller/generate.py |

## Files

- `stationary_vs_random_walk.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/kpss-dickey-fuller/stationary_vs_random_walk.csv)  
  SHA-256 `3b05311d0ea2e9ff443bfea95f41c7b28377ce26aec44e26db8933962bb92418`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/kpss-dickey-fuller/generate.py)  
  SHA-256 `094b7c99b36282cc13fa825cefc461cda186455c6152688b34e2bfda82add293`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/kpss-dickey-fuller/stationary_vs_random_walk.csv")
```

## Used by

- [Testing Time Series Stationarity with KPSS and Dickey-Fuller](https://medium.com/@kyle-t-jones/testing-time-series-stationarity-with-kpss-and-dickey-fuller-42fbee097d37)
