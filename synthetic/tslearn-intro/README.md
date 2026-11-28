# Synthetic data for "tslearn for Time Series Analysis with Python"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | classification_200x50.csv 200 rows x 51 columns; clustering_100x50.csv 100 rows x 50 columns; cross_validation_200x50.csv 200 rows x 51 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/tslearn-for-time-series-analysis-with-python-237b5139c67e |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/tslearn-intro/generate.py |

## Files

- `classification_200x50.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/tslearn-intro/classification_200x50.csv)  
  SHA-256 `115d9b87d97ccf455789bf3b0a06df5bc75669a412b323d2517c441b90065b01`
- `clustering_100x50.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/tslearn-intro/clustering_100x50.csv)  
  SHA-256 `02ed37090a8e3298030a361c564f7dcba7a601ad282765ee3ef36c422da26717`
- `cross_validation_200x50.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/tslearn-intro/cross_validation_200x50.csv)  
  SHA-256 `4da30786cbf60a39daf6e340b674c216570f9d04b5ec401bc01f34683c17a22b`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/tslearn-intro/generate.py)  
  SHA-256 `e6a7ef434e34e6328e54e4a1076a686c4c996ffd2086ad2cc4ee4258884e3438`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/tslearn-intro/classification_200x50.csv")
```

## Used by

- [tslearn for Time Series Analysis with Python](https://medium.com/@kyle-t-jones/tslearn-for-time-series-analysis-with-python-237b5139c67e)
