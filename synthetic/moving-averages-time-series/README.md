# Synthetic data for "Moving Averages in Time Series Analysis"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | small_series.csv 10 rows x 2 columns; stock_prices.csv 200 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/moving-averages-in-time-series-analysis-9739352378a5 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/moving-averages-time-series/generate.py |

## Files

- `small_series.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/moving-averages-time-series/small_series.csv)  
  SHA-256 `75f9b5c7d3a27e67d2ab9dfb5bf8eda49893314fb732eddbdd6a239d11562702`
- `stock_prices.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/moving-averages-time-series/stock_prices.csv)  
  SHA-256 `c7f07210e17dda324ca1b71afc9c07c6c17bb4a434a26e66326b28b819053ef2`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/moving-averages-time-series/generate.py)  
  SHA-256 `5aae4ea022dbb87f214c281a7564341630d277c6663bd66bd69e5ece146484cb`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/moving-averages-time-series/small_series.csv")
```

## Used by

- [Moving Averages in Time Series Analysis](https://medium.com/@kyle-t-jones/moving-averages-in-time-series-analysis-9739352378a5)
