# International airline passengers, monthly, 1949 to 1960 (Box-Jenkins)

Not hosted here. Download from the original source with `python scripts/fetch.py airline-passengers`.

| | |
|---|---|
| Coverage | 1949-01 to 1960-12, monthly |
| Shape | 144 rows |
| Source | Box and Jenkins, Time Series Analysis (1976), via Jason Brownlee's mirror |
| Source URL | https://github.com/jbrownlee/Datasets |
| License | Classic published dataset |
| Refresh | python scripts/fetch.py airline-passengers |

## Files

- `airline-passengers.csv`  
  SHA-256 `8cb51be753a718d9be5d76d7e238cc224792754676adc21faa59e954b0201621`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv")
```

## Used by

- [Dickey-Fuller Test for Stationarity in Time Series with Python](https://medium.com/@kyle-t-jones/dickey-fuller-test-for-stationarity-in-time-series-with-python-4e4bf1953eed)
- [Exploring Negative Theta for Time Series Forecasting in Python](https://medium.com/@kyle-t-jones/exploring-negative-theta-for-time-series-forecasting-in-python-0af751445fe2)
- [Fourier Transformations for Time Series Analysis with Python](https://medium.com/@kyle-t-jones/fourier-transformations-for-time-series-analysis-with-python-635747d1a35e)
- [Time Series Visualization for Business Analysis with Python](https://medium.com/@kyle-t-jones/time-series-visualization-for-business-analysis-with-python-5df695543d4a)
- [Working with Missing Data in Business Analytics](https://medium.com/@kyle-t-jones/working-with-missing-data-in-business-analytics-74b1f5f0efd2)
