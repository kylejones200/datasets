# NREL WIND Toolkit hourly wind data (HRRR-based, wtk-bchrrr-v1-0-0)

Not hosted here. Download from the original source with `python scripts/fetch.py nrel-wind-toolkit`.

| | |
|---|---|
| Coverage | The article requests lat 41.5, lon -93.5 (Iowa) for 2017 and 2018 |
| Shape | CSV from the WIND Toolkit download API |
| Source | National Renewable Energy Laboratory, WIND Toolkit |
| Source URL | https://developer.nrel.gov/docs/wind/wind-toolkit/ |
| License | Requires a free NREL API key; NREL data terms apply |
| Refresh | The article's own fetch_nrel_wind_data() with an NREL API key |

## Notes

The article simulates turbulence and turbine response on top of this real wind series (seed 42). developer.nrel.gov returned 502 through the build environment's proxy on 2026-11-27, so the request was not tested.

## Used by

- [Machine Learning on Topological Images to Classify Turbulence in Wind Farms](https://medium.com/@kyle-t-jones/machine-learning-on-topological-images-to-classify-turbulence-in-wind-farms-796a70ae1f1b)
