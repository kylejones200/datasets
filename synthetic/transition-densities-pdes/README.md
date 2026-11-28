# Synthetic data for "Transition Densities and Partial Differential Equations in Quantitative Finance"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | trinomial_path.csv 101 rows x 2 columns; fokker_planck_density.csv 500 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/transition-densities-and-partial-differential-equations-in-quantitative-finance-eceae7d8beb3 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/transition-densities-pdes/generate.py |

## Files

- `trinomial_path.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/transition-densities-pdes/trinomial_path.csv)  
  SHA-256 `bab6f9d3917249323e04b3d9fe9c3cf6f60df2b9b4d503adcf6695157a95e207`
- `fokker_planck_density.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/transition-densities-pdes/fokker_planck_density.csv)  
  SHA-256 `a5db535cd01561007b7a3bb4d9b43bc6b082d8118f9553413324f876a3f46862`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/transition-densities-pdes/generate.py)  
  SHA-256 `150f10db564a9687d0d3162a4690c3de212f45f6af35b71c9d8be477ecb38b91`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/transition-densities-pdes/trinomial_path.csv")
```

## Used by

- [Transition Densities and Partial Differential Equations in Quantitative Finance](https://medium.com/@kyle-t-jones/transition-densities-and-partial-differential-equations-in-quantitative-finance-eceae7d8beb3)
