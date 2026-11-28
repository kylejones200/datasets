# EIA electricity bulk download (ELEC)

Not hosted here. Download from the original source with `python scripts/fetch.py eia-elec-bulk`.

| | |
|---|---|
| Coverage | Every series in EIA's electricity dataset, as downloaded 2026-11-27 |
| Shape | 302 MB zipped (1.46 GB unzipped), one JSON object per series per line |
| Source | U.S. Energy Information Administration, Open Data bulk download |
| Source URL | https://www.eia.gov/opendata/bulkfiles.php |
| License | U.S. government work, public domain |
| Refresh | python scripts/fetch.py eia-elec-bulk |

## Files

- `ELEC.zip`  
  SHA-256 `4057ac4219a6648f2fe0c834105c37a513a5db66b537af75420cd5cfbbb26830`

## Notes

The article reads ELEC.parquet, a local conversion of this file. How the JSON lines were flattened to Parquet is an open question, so there is no one-line loader yet.

## Used by

- [Electric Load Forecasting with Machine Learning](https://medium.com/@kyle-t-jones/electric-load-forecasting-with-machine-learning-68d7bef4f641)
