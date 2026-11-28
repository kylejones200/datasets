# datasets

Shared data for Kyle Jones's [Medium articles](https://medium.com/@kyle-t-jones) and the ML for Power & Utilities (ml4u) work. One folder per dataset, grouped by domain. Each folder's README gives the source, license, coverage, a one-line loader and the articles that use it.

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/kylejones200/datasets/main"
egrid = pd.read_parquet(f"{BASE}/power/egrid-plants-1996-2023/egrid_all_plants_1996-2023.parquet")
```

**Bundled** datasets are committed here. **Fetch** datasets are not redistributed because their licenses do not allow it; run `python scripts/fetch.py <id>` to download them from the original source. **Pending** datasets have a known source and are not added yet.

Code in this repo is MIT licensed. Each dataset keeps its own license, listed in its folder.

To add or change a dataset, edit `catalog.yaml` and run `python scripts/build.py`. `python scripts/check.py` confirms that every bundled file exists, that every file loads, and that the raw URLs resolve.

## Catalog

| Domain | Dataset | Status | Articles | License |
|---|---|---|---|---|
| power | [U.S. net generation by fuel, all sectors, monthly](power/eia-net-generation-us-monthly/) | bundled | 11 | U.S. government work, public domain |
| power | [U.S. and Texas monthly net generation with weather and holiday features](power/eia-generation-monthly-enriched/) | bundled | 0 | Generation series public domain (EIA). |
| power | [ERCOT system load and demand-side resource telemetry, 15-minute](power/ercot-load/) | bundled | 12 | ERCOT public data. |
| power | [EPA eGRID plant-level emissions and generation, 1996 to 2023](power/egrid-plants-1996-2023/) | bundled | 7 | U.S. government work, public domain |
| power | [Morocco daily total electricity load, with weather and holiday features](power/morocco-daily-load/) | bundled | 0 | Open question |
| oil-gas | [SPE9 comparative solution project grid (Eclipse GRDECL)](oil-gas/spe9-grid/) | bundled | 1 | ODbL 1.0 (database), DbCL 1.0 (contents), stated in the file header |
| oil-gas | [SEG 2016 machine learning contest, well logs with facies labels](oil-gas/seg-2016-facies/) | fetch | 1 | Not openly licensed. |
| oil-gas | [Shell proved reserves restatements, 2003 to 2005 (two-clock vintages)](oil-gas/shell-reserves-vintages/) | bundled | 1 | Facts compiled from public filings |
| oil-gas | [North Dakota monthly well production (NDIC)](oil-gas/nd-production/) | pending | 7 | Public records |
| econ | [U.S. unemployment rate (UNRATE) real-time vintages](econ/fred-unrate-vintages/) | bundled | 3 | BLS data public domain; FRED terms apply to FRED-hosted copies |
| econ | [Amtrak annual ridership by station](econ/amtrak-ridership/) | bundled | 3 | Open question |
| econ | [U.S. rail transportation employment, 2x2 factorial extract](econ/rail-employment/) | bundled | 1 | Open question |
| econ | [England and Wales quarterly births, marriages and deaths, 1837 to 1983](econ/uk-vital-statistics/) | bundled | 2 | Open question |
| analytics | [New York Times COVID-19 cases and deaths by U.S. county (recent 30 days)](analytics/nyt-us-counties/) | fetch | 3 | NYT license, non-commercial use with credit to The New York Times. |
| analytics | [International airline passengers, monthly, 1949 to 1960 (Box-Jenkins)](analytics/airline-passengers/) | fetch | 4 | Classic published dataset |
| finance | [Shell plc (SHEL, formerly RDS-A) daily prices, 2019 to 2022](finance/shel-daily-2019-2022/) | fetch | 2 | Yahoo Finance terms restrict redistribution. |
| synthetic | [Synthetic Bakken-style density log for the mud-window tutorial](synthetic/stress-polygons-well-logs/) | bundled | 1 | MIT |
