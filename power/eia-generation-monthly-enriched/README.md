# U.S. and Texas monthly net generation with weather and holiday features

Built from sources, so there is no upstream file to link to. Joins EIA generation to weather and holiday features. No upstream file exists.

| | |
|---|---|
| Coverage | Jan 2001 to Jul 2025, monthly |
| Shape | 295 rows each; enriched files add 15 weather, holiday and lag columns |
| Source | EIA net generation joined to population-weighted weather at four locations per region |
| Source URL | https://www.eia.gov/electricity/data/browser/ |
| License | Generation series public domain (EIA). Weather source to confirm. |
| First committed | 2026-08-01 in kylejones200/time_series |
| Refresh | Open question. Enrichment pipeline lives in kylejones200/the-forecast-feature-trap. |

## Files

- `us_all_sectors_generation_monthly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly.csv)  
  SHA-256 `79929853be9b426c3d0d6b14f0c06ff5ddeb57b2792115982404acc7e669cec2`
- `us_all_sectors_generation_monthly_enriched.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly_enriched.csv)  
  SHA-256 `924769cd773a065f3ccb3141f499f84b92647971a736131104baf80cdd7b38e8`
- `us_all_sectors_generation_monthly_weather_locations.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly_weather_locations.csv)  
  SHA-256 `d4c4c74d56a5f0c1053de0806ed1a29cdc41b1ee072f182105f397b14a2f7a5d`
- `texas_all_sectors_generation_monthly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/texas_all_sectors_generation_monthly.csv)  
  SHA-256 `5c1397e0f83e681dcfaf1a410e4cb8f50cff4c64f522fc5ccbe8da20faae5dba`
- `texas_all_sectors_generation_monthly_enriched.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/texas_all_sectors_generation_monthly_enriched.csv)  
  SHA-256 `0a24bd84a87b6b30e9f03c84331f71b14c10561d1ee93664543609df26eefb11`
- `texas_all_sectors_generation_monthly_weather_locations.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/texas_all_sectors_generation_monthly_weather_locations.csv)  
  SHA-256 `8a43d7fadf2e458d0bfeb53a52659dd97a1093253fa86f8e20630ca07fc8e993`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-generation-monthly-enriched/us_all_sectors_generation_monthly.csv", parse_dates=["date"])
```
