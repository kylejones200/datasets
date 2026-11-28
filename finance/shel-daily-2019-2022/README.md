# Shell plc (SHEL, formerly RDS-A) daily prices, 2019 to 2022

Not hosted here. Download from the original source with `python scripts/fetch.py shel-daily-2019-2022`.

| | |
|---|---|
| Coverage | 2019-01-02 to 2022-01-31, trading days |
| Shape | 777 rows |
| Source | Yahoo Finance via yfinance |
| Source URL | https://finance.yahoo.com/quote/SHEL/history |
| License | Yahoo Finance terms restrict redistribution. Not redistributed here. |
| Refresh | python scripts/fetch.py shel-daily-2019-2022 |

## Files

- `shel_2019_2022.csv`

## Load

```python
import pandas as pd
pd.read_csv("finance/shel-daily-2019-2022/shel_2019_2022.csv", parse_dates=["Date"])
```

## Used by

- [European Call Option using binomial Pricing Model in Python](https://medium.com/@kyle-t-jones/european-call-option-using-binomial-pricing-model-in-python-daf8bebcedde)
- [Web Scraping, APIs, and Algorithmic Trading with Python](https://medium.com/@kyle-t-jones/web-scraping-apis-and-algorithmic-trading-with-python-e3dd00b350ba)
