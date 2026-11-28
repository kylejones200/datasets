# U.S. unemployment rate (UNRATE) real-time vintages

Not hosted here. Download from the original source with `python scripts/fetch.py fred-unrate-vintages`.

| | |
|---|---|
| Coverage | Every UNRATE vintage in ALFRED, observations from 1948-01 |
| Shape | One row per (period, vintage_date) revision: period, vintage_date, unrate |
| Source | BLS Current Population Survey via FRED/ALFRED (St. Louis Fed); vintages captured from public mirrors |
| Source URL | https://alfred.stlouisfed.org/series?seid=UNRATE |
| License | BLS data public domain; FRED terms apply to FRED-hosted copies |
| Refresh | FRED_API_KEY=... python scripts/fetch.py fred-unrate-vintages |

## Files

- `unrate_alfred.csv`

## Load

```python
import pandas as pd
pd.read_csv("econ/fred-unrate-vintages/unrate_alfred.csv", parse_dates=["period", "vintage_date"])
```

## Notes

The bitemporal articles use a smaller hand-captured panel kept in kylejones200/bitemporal/data. ALFRED reproduces and extends it.

## Used by

- [Reading the Receipts: Why Numbers Revise](https://medium.com/@kyle-t-jones/reading-the-receipts-why-numbers-revise-886cbb38ef76)
- [The Preliminary Estimate Is Not the Number](https://medium.com/@kyle-t-jones/the-preliminary-estimate-is-not-the-number-4720fb0b7b58)
- [The Two Clocks: A Field Guide to Bitemporal Time Series](https://medium.com/@kyle-t-jones/the-two-clocks-a-field-guide-to-bitemporal-time-series-5a5f089e501f)
