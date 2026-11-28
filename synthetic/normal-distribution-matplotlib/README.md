# Synthetic data for "Visualizing the normal distribution with Python and Matplotlib"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | normal_0_1_n1000.csv 1,000 rows x 1 columns; normal_50_10_n100000.csv 100,000 rows x 1 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/visualizing-the-normal-distribution-with-python-and-matplotlib-c501e3c594f8 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/normal-distribution-matplotlib/generate.py |

## Files

- `normal_0_1_n1000.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/normal-distribution-matplotlib/normal_0_1_n1000.csv)  
  SHA-256 `cdaebe2fc7bf39d93bdb6fcf7ec6ee2fa72a8415770d50c3d44465d5e42e431e`
- `normal_50_10_n100000.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/normal-distribution-matplotlib/normal_50_10_n100000.csv)  
  SHA-256 `f6a07d251029d8bc7046dade4c08298bf681da1cf0ff6b082ad1eff3256952cf`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/normal-distribution-matplotlib/generate.py)  
  SHA-256 `1c60cce12d59c422b90bebc0f673d86f6b1af591cacaaad17e092c54e4d17c26`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/normal-distribution-matplotlib/normal_0_1_n1000.csv")
```

## Used by

- [Visualizing the normal distribution with Python and Matplotlib](https://medium.com/@kyle-t-jones/visualizing-the-normal-distribution-with-python-and-matplotlib-c501e3c594f8)
