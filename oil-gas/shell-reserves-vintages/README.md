# Shell proved reserves restatements, 2003 to 2005 (two-clock vintages)

Files are in this folder.

| | |
|---|---|
| Coverage | YE2002 and YE2003 reserves, as reported from 2003-06-30 to 2005-02-04 |
| Shape | 6 rows (period, vintage_date, reserves_boe_bn, source, event) |
| Source | Shell annual reports, Form 20-F filings and restatement announcements |
| License | Facts compiled from public filings |
| Refresh | Static. |

## Files

- `shell_reserves_vintages.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/shell-reserves-vintages/shell_reserves_vintages.csv)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/shell-reserves-vintages/shell_reserves_vintages.csv", parse_dates=["period", "vintage_date"])
```

## Used by

- [Reserves Have Two Clocks: How Shell “Lost” 30% of Its Barrels Without Pumping Them](https://medium.com/@kyle-t-jones/reserves-have-two-clocks-how-shell-lost-30-of-its-barrels-without-pumping-them-815c9278e689)
