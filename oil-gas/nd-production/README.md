# North Dakota monthly well production (NDIC)

Not hosted here. Download from the original source with `python scripts/fetch.py nd-production`.

| | |
|---|---|
| Coverage | May 2015 to Sep 2026, monthly, every reporting well (Excel releases); Jan 2003 to Apr 2015 published as PDF only |
| Shape | merged_mpr_data.csv 2,546,052 well-months by 21 columns (ReportDate, API_WELLNO, FileNo, Company, WellName, Quarter, Section, Township, Range, County, FieldName, Pool, Oil, Wtr, Days, Runs, Gas, GasSold, Flared, Lat, Long); north_dakota_wells.csv 24,517 wells |
| Source | North Dakota Industrial Commission, Department of Mineral Resources, Oil and Gas Division, Monthly Production Reports |
| Source URL | https://www.dmr.nd.gov/oilgas/mprindex.asp |
| License | Public records of the State of North Dakota |
| Refresh | python scripts/fetch.py nd-production (ND_START=YYYY-MM and ND_END=YYYY-MM limit the months) |

## Files

- `merged_mpr_data.csv`
- `north_dakota_wells.csv`

## Load

```python
import pandas as pd
pd.read_csv("oil-gas/nd-production/merged_mpr_data.csv", dtype={"API_WELLNO": str}, parse_dates=["ReportDate"])
```

## Notes

NDIC publishes one file per month at https://www.dmr.nd.gov/oilgas/mpr/YYYY_MM.xlsx (sheet Oil). fetch.py caches those files in mpr/ (ND_CACHE=dir moves the cache), stacks them as published into merged_mpr_data.csv, and writes one row per well (latest operator, name, field, pool and location, plus first and last report month) to north_dakota_wells.csv. mpr_sha256.csv records the SHA-256 of every monthly file as downloaded on 2026-11-27; fetch.py warns when a month no longer matches. The files the articles originally read (north_dakota_production.csv, Bakken.csv, and merged_mpr_data_pdf.csv parsed from the pre-2015 PDF reports) were not preserved. The article code now loads two small extracts built from these monthly files by a build.py in each folder, with the selection frozen in that script - nd-production-well-sample (well-month panel for 500 Bakken wells from 2016-01) and nd-production-map-snapshots (every well, one month per year, with cumulative oil). The pre-2015 PDF reports are not parsed here.

## Used by

- Course introduction (draft)
- [Decline Curve Analysis for Oil & Gas Wells in the Bakken Formation in North Dakota](https://medium.com/@kyle-t-jones/decline-curve-analysis-for-oil-gas-wells-in-the-bakken-formation-in-north-dakota-ce4cbccb91e8)
- [Extending Newey-West to Panel Models for HAC estimators in Time Series](https://medium.com/@kyle-t-jones/extending-newey-west-to-panel-models-for-hac-estimators-in-time-series-55944439a7db)
- [Monotonic Time Series Forecasting in Oil & Gas: Modeling Cumulative Production in North Dakota…](https://medium.com/@kyle-t-jones/monotonic-time-series-forecasting-in-oil-gas-modeling-cumulative-production-in-north-dakota-8f59007b2ea9)
- [Scaling Machine Learning Workflows by Moving from Python to Spark](https://medium.com/@kyle-t-jones/scaling-machine-learning-workflows-by-moving-from-python-to-spark-e5294640376a)
- [Sweet Spot Analysis in North Dakota Oil and Gas Production](https://medium.com/@kyle-t-jones/sweet-spot-analysis-in-north-dakota-oil-and-gas-production-5358580431e9)
- [TimesFM for Time Series Forecasting in Python using Oil Production Data](https://medium.com/@kyle-t-jones/timesfm-for-time-series-forecasting-in-python-using-oil-production-data-b0a59b89d3ff)
