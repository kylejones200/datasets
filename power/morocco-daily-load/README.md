# Morocco daily total electricity load, with weather and holiday features

Files are in this folder.

| | |
|---|---|
| Coverage | 2022-09-14 to 2024-05-24, daily |
| Shape | 619 rows; enriched file adds 15 weather, holiday and lag columns |
| Source | Open question |
| License | Open question |
| Refresh | Open question |

## Files

- `morocco_daily_total_load.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/morocco-daily-load/morocco_daily_total_load.csv)
- `morocco_daily_total_load_enriched.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/morocco-daily-load/morocco_daily_total_load_enriched.csv)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/power/morocco-daily-load/morocco_daily_total_load.csv", parse_dates=["date"])
```
