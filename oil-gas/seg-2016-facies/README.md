# SEG 2016 machine learning contest, well logs with facies labels

Not redistributed. Download with `python scripts/fetch.py seg-2016-facies`.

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
- `validation_data_nofacies.csv`
- `blind_stuart_crawford_core_facies.csv`
- `facies_vectors.csv`

## Load

```python
import pandas as pd
pd.read_csv("oil-gas/seg-2016-facies/training_data.csv")
```

## Used by

- [Rock Type Classification from Well Logs using ML with Python](https://medium.com/@kyle-t-jones/rock-type-classification-from-well-logs-using-ml-with-python-19a7e30e12d7)
