# ERCOT system load and demand-side resource telemetry, 15-minute

Snapshot of the version the articles used. ERCOT serves many reports only for a rolling window, so this interval may no longer be downloadable.

| | |
|---|---|
| Coverage | 2024-12-24 to 2025-01-10, roughly 15-minute SCED intervals |
| Shape | ercot_load_data.csv 1,727 rows (date, values); ercot_dsr_load_gen.csv 2,112 rows (SCED Time Stamp, Repeated Hour Flag, SUM TELEM DSR LOAD, SUM TELEM DSR GEN) |
| Source | ERCOT public market information reports |
| Source URL | https://www.ercot.com/mp/data-products |
| License | ERCOT public data. Confirm report ID and terms. |
| First committed | 2025-01-17 in kylejones200/time_series |
| Refresh | Open question. Which ERCOT report produced these files? |

## Files

- `ercot_load_data.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/ercot-load/ercot_load_data.csv)  
  SHA-256 `b3791e2dc373bce8123c62d804a2b0608e347044fa40710ab8387da3d71dfd2e`
- `ercot_dsr_load_gen.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/ercot-load/ercot_dsr_load_gen.csv)  
  SHA-256 `56875ebb802678615fdfdee19e7e56da76d1dcbace1dab30b55c5e971e9e3cfc`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/power/ercot-load/ercot_load_data.csv", parse_dates=["date"])
```

## Notes

Also served at kylejones200/time_series/main/ercot_load_data.csv and data/ercot_load_data.csv for existing article links.

## Used by

- [Bayesian Time Series Analysis in Python (BSTS, BDLM, BNN, B Arima)](https://medium.com/@kyle-t-jones/bayesian-time-series-analysis-in-python-bsts-bdlm-bnn-b-arima-1ca74d6cc3de)
- [Comparing Deep Learning Architectures for Time Series in Python](https://medium.com/@kyle-t-jones/comparing-deep-learning-architectures-for-time-series-d8c3d4c8da3e)
- [Confidence Intervals for Time Series Forecasts with Python](https://medium.com/@kyle-t-jones/confidence-intervals-for-time-series-forecasts-95d2d3f81415)
- [Ensemble Models for Time Series Forecasting in Python](https://medium.com/@kyle-t-jones/using-classification-and-regression-techniques-in-ensemble-models-for-time-series-forecasting-in-5c240a7a1b70)
- [Feature Engineering for Time Series Forecasting in Python](https://medium.com/@kyle-t-jones/feature-engineering-for-time-series-forecasting-in-python-7c469f69e260)
- [Forecasting ERCOT Load with Amazon Chronos in Python](https://medium.com/@kyle-t-jones/forecasting-ercot-load-with-amazon-chronos-in-python-cf8be7a81a75)
- [H-Step Forecasting with the ARAR Algorithm in Python with statsmodels](https://medium.com/@kyle-t-jones/h-step-forecasting-with-the-arar-algorithm-in-python-with-statsmodels-43017792a863)
- [Merlion for Time Series Forecasting with Python](https://medium.com/@kyle-t-jones/merlion-for-time-series-forecasting-with-python-8bc2bb747aeb)
- [Nixtla Suite for Time Series Forecasting with Python](https://medium.com/@kyle-t-jones/nixtla-suite-for-time-series-forecasting-with-python-b0f318365e9b)
- [Seasonal and Trend Decomposition Methods for Time Series Forecasting](https://medium.com/@kyle-t-jones/seasonal-and-trend-decomposition-methods-for-time-series-forecasting-c5d4564c981a)
- [Using Darts for Time Series Analysis in Python](https://medium.com/@kyle-t-jones/using-darts-for-time-series-analysis-in-python-dc92e08c43e5)
- [Using Different Time Series Libraries in Python](https://medium.com/@kyle-t-jones/using-different-time-series-libraryies-in-python-220d6944c45d)
