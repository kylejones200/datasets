# Synthetic data for "Thermal Anomaly Detection at Mine Sites: Identifying Safety Risks"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | modis_like_lst.csv 92 rows x 6 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/thermal-anomaly-detection-at-mine-sites-identifying-safety-risks-35d561499694 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/mine-site-thermal-anomalies/generate.py |

## Files

- `modis_like_lst.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-site-thermal-anomalies/modis_like_lst.csv)  
  SHA-256 `44c12712f866ffe1a5de9be68078908d7e48ef9cb2ed9a510c5fea0a1021e5b0`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-site-thermal-anomalies/generate.py)  
  SHA-256 `190747de5a4d6b95793edec34c11f5a1b539c44a25bab6493cd702f039b43ce7`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/mine-site-thermal-anomalies/modis_like_lst.csv")
```

## Used by

- [Thermal Anomaly Detection at Mine Sites: Identifying Safety Risks](https://medium.com/@kyle-t-jones/thermal-anomaly-detection-at-mine-sites-identifying-safety-risks-35d561499694)
