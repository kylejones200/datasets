# ERCOT hourly native load by weather zone, annual files

Not hosted here. Download from the original source with `python scripts/fetch.py ercot-native-load`.

| | |
|---|---|
| Coverage | 2016 to 2026, one file per year; Native_Load_2025.xlsx covers all 8,760 hours of 2025 |
| Shape | Hour Ending plus COAST, EAST, FWEST, NORTH, NCENT, SOUTH, SCENT, WEST and ERCOT columns (MW) |
| Source | ERCOT, Hourly Load Data Archives |
| Source URL | https://www.ercot.com/gridinfo/load/load_hist |
| License | ERCOT public data |
| Refresh | ERCOT_YEARS=2025 python scripts/fetch.py ercot-native-load |

## Files

- `Native_Load_2025.zip`  
  SHA-256 `20f6699f4d1f577561e9581ce370a39b0b7af339c2c263c99c7b7fd605580854`

## Load

```python
import pandas as pd
pd.read_excel("power/ercot-native-load/Native_Load_2025.xlsx")
```

## Notes

ERCOT replaces the current year's file in place as the year fills in. The articles read a partial-year CSV export of the 2025 file (with the time column renamed Date) that was not kept, so the full-year file will give longer series than the articles show.

## Used by

- [Forecasting ERCOT Load with Amazon Chronos in Python](https://medium.com/@kyle-t-jones/forecasting-ercot-load-with-amazon-chronos-in-python-cf8be7a81a75)
- [Time Series Forecasting with Moirai](https://medium.com/@kyle-t-jones/time-series-forecasting-with-moirai-5d063a40e9ed)
