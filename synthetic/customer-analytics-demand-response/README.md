# Synthetic data for "Customer Analytics and Demand Response: AMI-driven segmentation and targeting for effective demand..."

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | smart_meter_hourly.csv 336 rows x 201 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/customer-analytics-and-demand-response-ami-driven-segmentation-and-targeting-for-effective-demand-540059580b23 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/customer-analytics-demand-response/generate.py |

## Files

- `smart_meter_hourly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/customer-analytics-demand-response/smart_meter_hourly.csv)  
  SHA-256 `bd0e65e185a9be12e719c126009925d739f3682c8308569ed9852cf4a45da284`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/customer-analytics-demand-response/generate.py)  
  SHA-256 `787d244d3c41fab6746b340cdbfa5b74757829a006cc9cb21afc3fc785a1c9b3`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/customer-analytics-demand-response/smart_meter_hourly.csv")
```

## Used by

- [Customer Analytics and Demand Response: AMI-driven segmentation and targeting for effective demand…](https://medium.com/@kyle-t-jones/customer-analytics-and-demand-response-ami-driven-segmentation-and-targeting-for-effective-demand-540059580b23)
