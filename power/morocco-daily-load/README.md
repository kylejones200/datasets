# Morocco daily total electricity load, with weather and holiday features

Snapshot of the version the articles used. Source not yet documented. Kept so the article reproduces.

| | |
|---|---|
| Coverage | 2022-09-14 to 2024-05-24, daily |
| Shape | 619 rows; enriched file adds 15 weather, holiday and lag columns |
| Source | Open question |
| License | Open question |
| First committed | 2026-11-27 in kylejones200/the-forecast-feature-trap |
| Refresh | Open question |

## Files

- `morocco_daily_total_load.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/morocco-daily-load/morocco_daily_total_load.csv)  
  SHA-256 `f6bb2f47dad8aea892c64f5a5d3d6c651203973f452e4ed3635a8f26b8153a67`
- `morocco_daily_total_load_enriched.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/morocco-daily-load/morocco_daily_total_load_enriched.csv)  
  SHA-256 `02a826dcb62bb5f5882700abbf90c13a97fb5e3f712be67189c7ac3d8ff80571`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/power/morocco-daily-load/morocco_daily_total_load.csv", parse_dates=["date"])
```
