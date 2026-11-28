# SEG 2016 machine learning contest, well logs with facies labels

Not hosted here. Download from the original source with `python scripts/fetch.py seg-2016-facies`.

| | |
|---|---|
| Coverage | 10 wells in facies_vectors.csv, including the Recruit F9 pseudo-well |
| Shape | training_data.csv 3,232 labeled rows; facies_vectors.csv 4,149 rows |
| Source | SEG Geophysical Tutorial ML contest, October 2016 (Brendon Hall) |
| Source URL | https://github.com/seg/2016-ml-contest |
| License | Not openly licensed. The contest repo asks users to treat the data as proprietary, for contest use only. Not redistributed here. |
| Refresh | python scripts/fetch.py seg-2016-facies |

## Files

- `training_data.csv`  
  SHA-256 `8a74b444a165ce2ff97b11b5cf3c8b3fb796078d79f27b18b279d4e6b653be83`
- `validation_data_nofacies.csv`  
  SHA-256 `c03ad96bfa3c8b23ffff261ed8affa73b14cb5513e938d1f1168c30a983f5360`
- `blind_stuart_crawford_core_facies.csv`  
  SHA-256 `025e228cd4b5aee50225ec91822929924acebbaf2d9e18fff202bf4c5f64e1fe`
- `facies_vectors.csv`  
  SHA-256 `83fd9d15bbab3aed0c1dca20e7c7d2befedd110b04ee21f8c790ac03d70aa70b`

## Load

```python
import pandas as pd
pd.read_csv("oil-gas/seg-2016-facies/training_data.csv")
```

## Used by

- [Rock Type Classification from Well Logs using ML with Python](https://medium.com/@kyle-t-jones/rock-type-classification-from-well-logs-using-ml-with-python-19a7e30e12d7)
