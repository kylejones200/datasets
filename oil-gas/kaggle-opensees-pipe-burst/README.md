# OpenSees pipe burst condition dataset (Kaggle)

Not hosted here. Download from the original source with `python scripts/fetch.py kaggle-opensees-pipe-burst`.

| | |
|---|---|
| Coverage | OpenSees finite-element simulation cycles for a pressurized pipe |
| Source | Kaggle, input to the notebook ayomidezulkazeem/opensees-data-gen |
| Source URL | https://www.kaggle.com/code/ayomidezulkazeem/opensees-data-gen/input |
| License | Kaggle dataset terms; confirm with the uploader |
| Refresh | Download from Kaggle while signed in |

## Files

- `Opensees_Pipe_Burst_Condition_Dataset.csv`

## Load

```python
import pandas as pd
pd.read_csv("oil-gas/kaggle-opensees-pipe-burst/Opensees_Pipe_Burst_Condition_Dataset.csv")
```

## Notes

Simulation output published by a third party, so the article counts as real-data here. The article enlarges it with seeded Gaussian noise (seed 42).

## Used by

- [Predicting Pipeline Burst Conditions Using Machine Learning on OpenSees Simulation Data (PVT)](https://medium.com/@kyle-t-jones/predicting-pipeline-burst-conditions-using-machine-learning-on-opensees-simulation-data-pvt-6e0edc8a9caa)
