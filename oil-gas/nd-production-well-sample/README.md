# North Dakota monthly well production, sample of 500 Bakken wells (NDIC)

Built from sources, so there is no upstream file to link to. Extract of the NDIC monthly reports small enough for article code to load by URL. The full stack (nd-production) is about 450 MB as CSV and stays a link dataset.

| | |
|---|---|
| Coverage | Jan 2016 to Sep 2026, monthly, 500 wells |
| Shape | 58,667 well-months by 16 columns (ReportDate, API_WELLNO, WellName, Company, County, FieldName, Pool, Oil, Wtr, Days, Runs, Gas, GasSold, Lat, Long, Cumulative_Oil) |
| Source | North Dakota Industrial Commission, Department of Mineral Resources, Oil and Gas Division, Monthly Production Reports |
| Source URL | https://www.dmr.nd.gov/oilgas/mprindex.asp |
| License | Public records of the State of North Dakota |
| First committed | 2026-11-28 in kylejones200/datasets |
| Refresh | python oil-gas/nd-production-well-sample/build.py (downloads the monthly reports through scripts/fetch.py; ND_CACHE=dir moves the download cache) |

## Files

- `nd_well_sample.parquet` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/nd-production-well-sample/nd_well_sample.parquet)  
  SHA-256 `c5190aca6d09fa9b6a1c1410a9ad331d8c27e66c9afeaef8dace8018569dc70a`
- `build.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/nd-production-well-sample/build.py)  
  SHA-256 `88c377fb4a98beba92d77c1e847e99846331f1c50b616bf6c4e2cc3c5768358e`

## Load

```python
import pandas as pd
pd.read_parquet("https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/nd-production-well-sample/nd_well_sample.parquet")
```

## Notes

Selection, frozen at the top of build.py: rows with Pool == BAKKEN and ReportDate from 2016-01 to 2026-09; wells with at least 60 months of Oil > 0 in that window (15,029 wells qualify); 500 of them drawn without replacement with numpy.random.default_rng(42) from the qualifying API numbers in sorted order; all of their BAKKEN rows in the window. API_WELLNO is a 14-digit string. Cumulative_Oil is the running sum of Oil per well in report order from 2016-01, not from first production. Built from the May 2015 onward Excel releases only. The files the articles originally read (north_dakota_production.csv, Bakken.csv, merged_mpr_data_pdf.csv) were not preserved, so numbers computed from this extract may differ from those printed in the articles. The SHA-256 is of the file as written by pyarrow 26.0.1; another pyarrow version can write different bytes for the same rows.

## Used by

- Course introduction (draft)
- [Decline Curve Analysis for Oil & Gas Wells in the Bakken Formation in North Dakota](https://medium.com/@kyle-t-jones/decline-curve-analysis-for-oil-gas-wells-in-the-bakken-formation-in-north-dakota-ce4cbccb91e8)
- [Extending Newey-West to Panel Models for HAC estimators in Time Series](https://medium.com/@kyle-t-jones/extending-newey-west-to-panel-models-for-hac-estimators-in-time-series-55944439a7db)
- [Monotonic Time Series Forecasting in Oil & Gas: Modeling Cumulative Production in North Dakota…](https://medium.com/@kyle-t-jones/monotonic-time-series-forecasting-in-oil-gas-modeling-cumulative-production-in-north-dakota-8f59007b2ea9)
- [Scaling Machine Learning Workflows by Moving from Python to Spark](https://medium.com/@kyle-t-jones/scaling-machine-learning-workflows-by-moving-from-python-to-spark-e5294640376a)
- [TimesFM for Time Series Forecasting in Python using Oil Production Data](https://medium.com/@kyle-t-jones/timesfm-for-time-series-forecasting-in-python-using-oil-production-data-b0a59b89d3ff)
