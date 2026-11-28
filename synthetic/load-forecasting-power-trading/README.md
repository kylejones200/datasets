# Synthetic data for "Getting started with Load Forecasting for Power Trading using Data Analytics for Energy Markets"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | load_curve_one_day.csv 24 rows x 6 columns; week_ahead_hourly.csv 168 rows x 8 columns; historical_ten_days.csv 240 rows x 6 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/load-forecasting-for-power-trading-getting-started-with-analytics-for-energy-markets-3d6f6762c94f |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/load-forecasting-power-trading/generate.py |

## Files

- `load_curve_one_day.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/load-forecasting-power-trading/load_curve_one_day.csv)  
  SHA-256 `fb688f6bd15604f39ddf780f041de98c16749e428d24d955065a15ab12d59078`
- `week_ahead_hourly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/load-forecasting-power-trading/week_ahead_hourly.csv)  
  SHA-256 `c557c0c1c459c325e9656d232ed3eb3f13c729527ff1d9c01340d110e3941764`
- `historical_ten_days.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/load-forecasting-power-trading/historical_ten_days.csv)  
  SHA-256 `a49d1d870f17929350ca6bf060441d23ac050215ce1bd7f821ce11a855f1e829`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/load-forecasting-power-trading/generate.py)  
  SHA-256 `7eded958a77f30a82be110e8d94f58af1c028e82f1a4cb6096ce9e1e41429c08`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/load-forecasting-power-trading/load_curve_one_day.csv")
```

## Used by

- [Getting started with Load Forecasting for Power Trading using Data Analytics for Energy Markets](https://medium.com/@kyle-t-jones/load-forecasting-for-power-trading-getting-started-with-analytics-for-energy-markets-3d6f6762c94f)
