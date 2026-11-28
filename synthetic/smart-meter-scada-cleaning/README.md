# Synthetic data for "Data sources, cleaning, resampling, and integration for Electric Utility Analytics"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | smart_meter_sample.csv 96 rows x 2 columns; scada_frequency.csv 1,440 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/data-sources-cleaning-resampling-and-integration-for-electric-utility-analytics-4efb4d20ee01 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/smart-meter-scada-cleaning/generate.py |

## Files

- `smart_meter_sample.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/smart-meter-scada-cleaning/smart_meter_sample.csv)  
  SHA-256 `68e275bd757e4e021832b3eb996c9ad7c6c5b9c86d2babfa15c6355558198e3e`
- `scada_frequency.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/smart-meter-scada-cleaning/scada_frequency.csv)  
  SHA-256 `ab7fa842644c5be2e5aa8bd67c861ad7d62048d458d82a226b50987799594a24`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/smart-meter-scada-cleaning/generate.py)  
  SHA-256 `fca915fe9aed917d5a38d5b577fe73709f4a305514cf36d367ba55dbcbe438fc`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/smart-meter-scada-cleaning/smart_meter_sample.csv")
```

## Used by

- [Data sources, cleaning, resampling, and integration for Electric Utility Analytics](https://medium.com/@kyle-t-jones/data-sources-cleaning-resampling-and-integration-for-electric-utility-analytics-4efb4d20ee01)
