# Synthetic data for "Pipeline SCADA Forecasting: Predicting Flow and Pressure with Physics-Informed Machine Learning in..."

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | pipeline_scada_hourly.csv 672 rows x 6 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/pipeline-scada-forecasting-predicting-flow-and-pressure-with-physics-informed-machine-learning-in-e15dcf3c7cea |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/pipeline-scada-forecasting/generate.py |

## Files

- `pipeline_scada_hourly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-scada-forecasting/pipeline_scada_hourly.csv)  
  SHA-256 `bb52a39bdc497934513574d31cbfaefc5d13c9decb9d0be640e894786bab36bd`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-scada-forecasting/generate.py)  
  SHA-256 `35e52d9b002d88b3e9ad0bac672cabaa827ee8d94b1409637d84c2a65cab04ef`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-scada-forecasting/pipeline_scada_hourly.csv")
```

## Used by

- [Pipeline SCADA Forecasting: Predicting Flow and Pressure with Physics-Informed Machine Learning in…](https://medium.com/@kyle-t-jones/pipeline-scada-forecasting-predicting-flow-and-pressure-with-physics-informed-machine-learning-in-e15dcf3c7cea)
