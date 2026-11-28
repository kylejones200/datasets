# U.S. unemployment rate (UNRATE) real-time vintages

Files are in this folder.

| | |
|---|---|
| Coverage | Observations 1948-01 to 2025-06; three captured vintages plus ALFRED anchor points |
| Shape | unrate_vintages.csv 2,641 rows (period, vintage_date, unrate, source); SCD2 table 956 rows |
| Source | BLS Current Population Survey via FRED/ALFRED (St. Louis Fed); vintages captured from public mirrors |
| Source URL | https://alfred.stlouisfed.org/series?seid=UNRATE |
| License | BLS data public domain; FRED terms apply to FRED-hosted copies |
| Refresh | In kylejones200/bitemporal, run `bitemporal fetch --alfred` with FRED_API_KEY set. |

## Files

- `unrate_vintages.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/fred-unrate-vintages/unrate_vintages.csv)
- `unrate_bitemporal_scd2.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/fred-unrate-vintages/unrate_bitemporal_scd2.csv)
- `_raw_vintage_2018.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/fred-unrate-vintages/_raw_vintage_2018.csv)
- `_raw_vintage_2020.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/fred-unrate-vintages/_raw_vintage_2020.csv)
- `_raw_vintage_2025.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/econ/fred-unrate-vintages/_raw_vintage_2025.csv)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/econ/fred-unrate-vintages/unrate_vintages.csv", parse_dates=["period", "vintage_date"])
```

## Used by

- [Reading the Receipts: Why Numbers Revise](https://medium.com/@kyle-t-jones/reading-the-receipts-why-numbers-revise-886cbb38ef76)
- [The Preliminary Estimate Is Not the Number](https://medium.com/@kyle-t-jones/the-preliminary-estimate-is-not-the-number-4720fb0b7b58)
- [The Two Clocks: A Field Guide to Bitemporal Time Series](https://medium.com/@kyle-t-jones/the-two-clocks-a-field-guide-to-bitemporal-time-series-5a5f089e501f)
