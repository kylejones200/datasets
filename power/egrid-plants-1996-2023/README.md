# EPA eGRID plant-level emissions and generation, 1996 to 2023

Built from sources, so there is no upstream file to link to. Stacks 28 annual eGRID editions into one table. EPA publishes each edition separately.

| | |
|---|---|
| Coverage | eGRID data years 1996 to 2023, annual |
| Shape | 108,129 plant-years by 348 columns |
| Source | U.S. EPA Emissions & Generation Resource Integrated Database (eGRID) |
| Source URL | https://www.epa.gov/egrid |
| License | U.S. government work, public domain |
| First committed | 2025-10-06 in kylejones200/electric_utilities |
| Refresh | Open question. Document how the annual eGRID plant sheets were stacked and harmonized. |

## Files

- `egrid_all_plants_1996-2023.parquet` (https://raw.githubusercontent.com/kylejones200/datasets/main/power/egrid-plants-1996-2023/egrid_all_plants_1996-2023.parquet)  
  SHA-256 `c80044c3a0beb517c627088217a83767efe06acb5e7253abaf33ba4939a249df`

## Load

```python
import pandas as pd
pd.read_parquet("https://raw.githubusercontent.com/kylejones200/datasets/main/power/egrid-plants-1996-2023/egrid_all_plants_1996-2023.parquet")
```

## Notes

Column names vary by eGRID edition and were stacked as published. Moved here from kylejones200/electric_utilities.

## Used by

- [Clustering 12,000 Power Plants: Finding Natural Groups in Energy Data](https://medium.com/@kyle-t-jones/clustering-12-000-power-plants-finding-natural-groups-in-energy-data-0e58e8803b03)
- [Detecting Suspicious Emissions Patterns in America’s Power Plants in Python](https://medium.com/@kyle-t-jones/detecting-suspicious-emissions-patterns-in-americas-power-plants-99a782755b32)
- [Finding the Needles: Anomaly Detection in Power Plant Operations](https://medium.com/@kyle-t-jones/finding-the-needles-anomaly-detection-in-power-plant-operations-1c5b18e2a56f)
- [Forecasting National CO₂ Emissions with a Time Series Pipeline in Python](https://medium.com/@kyle-t-jones/forecasting-national-co%E2%82%82-emissions-with-a-time-series-pipeline-in-python-fc620ce0a119)
- [Predicting Multiple Pollutants Simultaneously: How Multi-Task Learning Improves Emissions…](https://medium.com/@kyle-t-jones/predicting-multiple-pollutants-simultaneously-how-multi-task-learning-improves-emissions-54af19943bed)
- [Time Series Forecasting for Power Plant Emissions: LSTM, XGBoost, and SARIMA](https://medium.com/@kyle-t-jones/time-series-forecasting-for-power-plant-emissions-lstm-xgboost-and-sarima-5b69867faa86)
- [What Unsupervised Learning Reveals About America’s Power Grid using Python](https://medium.com/@kyle-t-jones/what-unsupervised-learning-reveals-about-americas-power-grid-using-python-263799c49566)
