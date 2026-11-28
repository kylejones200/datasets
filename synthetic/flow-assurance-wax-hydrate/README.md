# Synthetic data for "Flow Assurance Risk Prediction: Preventing Wax and Hydrate Blockages in Subsea Pipelines"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | pipeline_telemetry.csv 4,000 rows x 10 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/flow-assurance-risk-prediction-preventing-wax-and-hydrate-blockages-in-subsea-pipelines-3b78edadb561 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/flow-assurance-wax-hydrate/generate.py |

## Files

- `pipeline_telemetry.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/flow-assurance-wax-hydrate/pipeline_telemetry.csv)  
  SHA-256 `17d1f22394de8ca24bca5c605253e9fd1827a8562c6cdf709dcb96d0a8f87182`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/flow-assurance-wax-hydrate/generate.py)  
  SHA-256 `5f6704f7d4b1c57d513014dfba659ddd401879e9cb5bba8749214960cebd359a`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/flow-assurance-wax-hydrate/pipeline_telemetry.csv")
```

## Used by

- [Flow Assurance Risk Prediction: Preventing Wax and Hydrate Blockages in Subsea Pipelines](https://medium.com/@kyle-t-jones/flow-assurance-risk-prediction-preventing-wax-and-hydrate-blockages-in-subsea-pipelines-3b78edadb561)
