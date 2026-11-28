# Synthetic data for "Outage Prediction and Reliability Analytics: Storm-driven outage risk prediction and long-term..."

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | storm_outages.csv 1,500 rows x 5 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term-7b98623dbee8 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/storm-outage-prediction/generate.py |

## Files

- `storm_outages.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/storm-outage-prediction/storm_outages.csv)  
  SHA-256 `fed39f34134992c0d758cb09207bc2c165b5316bdb2c088778f6c0ef29af3901`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/storm-outage-prediction/generate.py)  
  SHA-256 `c332633e1469332f3323d664ffc4e544cbb698bdbe27b96fc0a9e753d37aeb8a`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/storm-outage-prediction/storm_outages.csv")
```

## Used by

- [Outage Prediction and Reliability Analytics: Storm-driven outage risk prediction and long-term…](https://medium.com/@kyle-t-jones/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term-7b98623dbee8)
