# Shell proved reserves restatements, 2003 to 2005 (two-clock vintages)

Built from sources, so there is no upstream file to link to. Compiled by hand from Shell filings and announcements.

| | |
|---|---|
| Coverage | YE2002 and YE2003 reserves, as reported from 2003-06-30 to 2005-02-04 |
| Shape | 6 rows (period, vintage_date, reserves_boe_bn, source, event) |
| Source | Shell annual reports, Form 20-F filings and restatement announcements |
| License | Facts compiled from public filings |
| First committed | 2026-06-20 in kylejones200/bitemporal |
| Refresh | Static. |

## Files

- `shell_reserves_vintages.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/shell-reserves-vintages/shell_reserves_vintages.csv)  
  SHA-256 `4c9eb61fcf751f3f83e15c18777c56dd5c207ac050f8f8047f8b7848aa7387cf`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/shell-reserves-vintages/shell_reserves_vintages.csv", parse_dates=["period", "vintage_date"])
```

## Used by

- [Reserves Have Two Clocks: How Shell “Lost” 30% of Its Barrels Without Pumping Them](https://medium.com/@kyle-t-jones/reserves-have-two-clocks-how-shell-lost-30-of-its-barrels-without-pumping-them-815c9278e689)
