# U.S. net generation by fuel, all sectors, monthly

Snapshot of the version the articles used. EIA revises recent months and the Electricity Data Browser has no stable file URL. The article numbers depend on this export.

| | |
|---|---|
| Coverage | Jan 2001 to Aug 2025, monthly, newest first |
| Shape | 296 rows; Month plus all fuels, coal, natural gas, nuclear, conventional hydro, wind, all solar (thousand MWh) |
| Source | U.S. Energy Information Administration, Electricity Data Browser |
| Source URL | https://www.eia.gov/electricity/data/browser/ |
| License | U.S. government work, public domain |
| First committed | 2025-11-08 in kylejones200/time_series (export covers through Aug 2025) |
| Refresh | Re-export "Net generation, United States, all sectors, monthly" from the Electricity Data Browser. |

## Files

- `Net_generation_United_States_all_sectors_monthly.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-net-generation-us-monthly/Net_generation_United_States_all_sectors_monthly.csv)  
  SHA-256 `f0feeaa5fe103c0587734453225b3ff98a9eebe1617abecc8194f3e1d6e047ef`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/power/eia-net-generation-us-monthly/Net_generation_United_States_all_sectors_monthly.csv", skiprows=4)  # four metadata lines precede the header
```

## Notes

Raw browser export. The first four lines are title, URL, export timestamp and source.

## Used by

- [Aeon for Time Series Clustering with Python](https://medium.com/@kyle-t-jones/aeon-for-time-series-clustering-with-python-82229ac63282)
- [Anomaly Detection in Time Series Data with Python](https://medium.com/@kyle-t-jones/anomaly-detection-in-time-series-data-with-python-5a15089636db)
- [Bayesian Time Series Forecasting using Orbit-ML and Prophet in Python](https://medium.com/@kyle-t-jones/bayesian-time-series-forecasting-using-orbin-ml-and-prophet-in-python-181077b3b388)
- [Dickey-Fuller Test for Stationarity in Time Series with Python](https://medium.com/@kyle-t-jones/dickey-fuller-test-for-stationarity-in-time-series-with-python-4e4bf1953eed)
- [Exponential Smoothing for Time Series Forecasting with Python](https://medium.com/@kyle-t-jones/exponential-smoothing-for-time-series-forecasting-with-python-5ee25ef3eed5)
- [Forecasting ERCOT Load with Amazon Chronos in Python](https://medium.com/@kyle-t-jones/forecasting-ercot-load-with-amazon-chronos-in-python-cf8be7a81a75)
- [Forecasting Energy Demand with IBM Granite TinyTimeMixer](https://medium.com/@kyle-t-jones/forecasting-energy-demand-with-ibm-granite-tinytimemixer-abd16836238a)
- [N-BEATS for Time Series Forecasting in Python](https://medium.com/@kyle-t-jones/n-beats-for-time-series-forecasting-in-python-b4a61858fe49)
- [Predicting Sunspots with ARIMA, Theta, and TBATS in DARTS with Python](https://medium.com/@kyle-t-jones/predicting-sunspots-with-arima-theta-and-tbats-in-darts-with-python-bdbb117ae411)
- [Time Series Forecasting with Moirai](https://medium.com/@kyle-t-jones/time-series-forecasting-with-moirai-5d063a40e9ed)
- [TimesFM for Time Series Forecasting in Python using Oil Production Data](https://medium.com/@kyle-t-jones/timesfm-for-time-series-forecasting-in-python-using-oil-production-data-b0a59b89d3ff)
