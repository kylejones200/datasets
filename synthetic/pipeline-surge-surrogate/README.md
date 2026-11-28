# Synthetic data for "Using ML for Surge and Overpressure Surrogate Modeling for Real-Time Pipeline Transient Analysis"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | surge_scenarios_walkthrough.csv 5,000 rows x 7 columns; surge_scenarios.csv 5,000 rows x 7 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/using-ml-for-surge-and-overpressure-surrogate-modeling-for-real-time-pipeline-transient-analysis-3ba2419dfd19 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/pipeline-surge-surrogate/generate.py |

## Files

- `surge_scenarios_walkthrough.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-surge-surrogate/surge_scenarios_walkthrough.csv)  
  SHA-256 `8de90cb388920946e6d793a9f047694b84b70ccf31287bf0737e22d5b396118f`
- `surge_scenarios.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-surge-surrogate/surge_scenarios.csv)  
  SHA-256 `9d3d2c36921ebcd96885f9804f5eec34e39c16dca2c08dcf625139794cf9a4c8`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-surge-surrogate/generate.py)  
  SHA-256 `a7c27d0c96cd968e1b65b08f842a489bb687fab79e28747c5b90531213c5d3e9`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-surge-surrogate/surge_scenarios_walkthrough.csv")
```

## Used by

- [Using ML for Surge and Overpressure Surrogate Modeling for Real-Time Pipeline Transient Analysis](https://medium.com/@kyle-t-jones/using-ml-for-surge-and-overpressure-surrogate-modeling-for-real-time-pipeline-transient-analysis-3ba2419dfd19)
