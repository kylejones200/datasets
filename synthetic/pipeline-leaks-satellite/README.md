# Synthetic data for "Detecting Pipeline Leaks from Space: Multi-Sensor Satellite Monitoring at Scale with Databricks"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | tropomi_like_ch4.csv 3,100 rows x 8 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/detecting-pipeline-leaks-from-space-multi-sensor-satellite-monitoring-at-scale-with-databricks-6d28bc1e4eea |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/pipeline-leaks-satellite/generate.py |

## Files

- `tropomi_like_ch4.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-leaks-satellite/tropomi_like_ch4.csv)  
  SHA-256 `c7cbaad8fa35cb8ea2d5ec541247e981d774e603276f6a56421d1061b7cf93dd`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-leaks-satellite/generate.py)  
  SHA-256 `d94fa06f70e1129faa7dd9d915418faba4f38f174443fe3c5e50c24f15432aeb`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-leaks-satellite/tropomi_like_ch4.csv")
```

## Used by

- [Detecting Pipeline Leaks from Space: Multi-Sensor Satellite Monitoring at Scale with Databricks](https://medium.com/@kyle-t-jones/detecting-pipeline-leaks-from-space-multi-sensor-satellite-monitoring-at-scale-with-databricks-6d28bc1e4eea)
