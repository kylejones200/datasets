# Synthetic data for "Machine Learning Methods for to Electric Utilities (Regression, classification, and clustering)"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | regression_temperature_load.csv 200 rows x 2 columns; classification_equipment_failure.csv 200 rows x 3 columns; clustering_load_profiles.csv 150 rows x 24 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/machine-learning-methods-for-to-electric-utilities-regression-classification-and-clustering-cf6ed4275f5e |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/ml-methods-electric-utilities/generate.py |

## Files

- `regression_temperature_load.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-methods-electric-utilities/regression_temperature_load.csv)  
  SHA-256 `2e4e6cdd3b9fea2a48c7ba94ded9feb14898fe072302598f1cd1c51cf983de50`
- `classification_equipment_failure.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-methods-electric-utilities/classification_equipment_failure.csv)  
  SHA-256 `d272e6cb4e549b9824ee586b8fc4104aeb193843626c3f2d7bbe0079579faeb4`
- `clustering_load_profiles.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-methods-electric-utilities/clustering_load_profiles.csv)  
  SHA-256 `e69178370ce3e1d86cac35459a87a93b9dba8a107e2acec660ef3bbe997742ca`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-methods-electric-utilities/generate.py)  
  SHA-256 `c2c7b8fdf9262824c7588c42f44e9a85f9692c29ae0e79f76e79661e69f247fd`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/ml-methods-electric-utilities/regression_temperature_load.csv")
```

## Used by

- [Machine Learning Methods for to Electric Utilities (Regression, classification, and clustering)](https://medium.com/@kyle-t-jones/machine-learning-methods-for-to-electric-utilities-regression-classification-and-clustering-cf6ed4275f5e)
