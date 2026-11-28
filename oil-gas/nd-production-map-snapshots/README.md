# North Dakota well locations and cumulative oil, one month per year (NDIC)

Built from sources, so there is no upstream file to link to. Extract of the NDIC monthly reports small enough for article code to load by URL. The full stack (nd-production) is about 450 MB as CSV and stays a link dataset.

| | |
|---|---|
| Coverage | January of each year 2016 to 2026 plus Sep 2026, every reporting well (24,360 wells) |
| Shape | 226,978 rows by 8 columns (ReportDate, API_WELLNO, Lat, Long, County, Pool, Oil, Cumulative_Oil) |
| Source | North Dakota Industrial Commission, Department of Mineral Resources, Oil and Gas Division, Monthly Production Reports |
| Source URL | https://www.dmr.nd.gov/oilgas/mprindex.asp |
| License | Public records of the State of North Dakota |
| First committed | 2026-11-28 in kylejones200/datasets |
| Refresh | python oil-gas/nd-production-map-snapshots/build.py (downloads the monthly reports through scripts/fetch.py; ND_CACHE=dir moves the download cache) |

## Files

- `nd_map_snapshots.parquet` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/nd-production-map-snapshots/nd_map_snapshots.parquet)  
  SHA-256 `b61de05fcdcaf68d64b0c898b548abd9cc1ccf31aafcb7813e2854f08406d447`
- `build.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/nd-production-map-snapshots/build.py)  
  SHA-256 `0ab4e63140b5e0e885993e2c306006b3e222f8e4d38876d694f10ff81bca5b7b`

## Load

```python
import pandas as pd
pd.read_parquet("https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/nd-production-map-snapshots/nd_map_snapshots.parquet")
```

## Notes

One row per well, pool and snapshot month, for every well in that month's report, all pools. Cumulative_Oil is the running sum of Oil per well and pool from May 2015 (the first Excel release) through the snapshot month, so wells producing before May 2015 start from zero there. Where a monthly report leaves Oil blank, Oil and Cumulative_Oil are blank on that row and the running sum skips it. Rows are kept as published, including the few well-pool-months that appear twice in one report. Snapshots and the last month are frozen at the top of build.py. Built from the May 2015 onward Excel releases only. The files the articles originally read (north_dakota_production.csv, Bakken.csv, merged_mpr_data_pdf.csv) were not preserved, so numbers computed from this extract may differ from those printed in the articles. The SHA-256 is of the file as written by pyarrow 26.0.1; another pyarrow version can write different bytes for the same rows.

## Used by

- [Sweet Spot Analysis in North Dakota Oil and Gas Production](https://medium.com/@kyle-t-jones/sweet-spot-analysis-in-north-dakota-oil-and-gas-production-5358580431e9)
