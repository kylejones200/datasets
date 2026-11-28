# U.S. and Texas monthly net generation with weather and holiday features

Files are in this folder.

| | |
|---|---|
| Coverage | Jan 2001 to Jul 2025, monthly |
| Shape | 295 rows each; enriched files add 15 weather, holiday and lag columns |
| Source | EIA net generation joined to population-weighted weather at four locations per region |
| Source URL | https://www.eia.gov/electricity/data/browser/ |
| License | Generation series public domain (EIA). Weather source to confirm. |
| Refresh | Open question. Enrichment pipeline lives in kylejones200/the-forecast-feature-trap. |

## Files

- `us_all_sectors_generation_monthly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly.csv)
- `us_all_sectors_generation_monthly_enriched.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly_enriched.csv)
- `us_all_sectors_generation_monthly_weather_locations.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly_weather_locations.csv)
- `texas_all_sectors_generation_monthly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/texas_all_sectors_generation_monthly.csv)
- `texas_all_sectors_generation_monthly_enriched.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/texas_all_sectors_generation_monthly_enriched.csv)
- `texas_all_sectors_generation_monthly_weather_locations.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/texas_all_sectors_generation_monthly_weather_locations.csv)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly.csv", parse_dates=["date"])
```
