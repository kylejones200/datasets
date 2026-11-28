# NASA C-MAPSS turbofan engine degradation simulation data

Not hosted here. Download from the original source with `python scripts/fetch.py nasa-cmapss`.

| | |
|---|---|
| Coverage | Four subsets FD001 to FD004; FD001 has 100 training engines, FD003 has 100 |
| Shape | train_FD001.txt 20,631 rows and train_FD003.txt 24,720 rows of 26 space-separated columns (unit, cycle, 3 settings, 21 sensors); RUL_FD001.txt 100 rows |
| Source | Saxena, Goebel, Simon and Eklund, Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation (2008), NASA Ames Prognostics Center of Excellence |
| Source URL | https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ |
| License | U.S. government work, public domain |
| Refresh | python scripts/fetch.py nasa-cmapss |

## Files

- `CMAPSS.zip`  
  SHA-256 `c9c5dec12a945a82e8bb4446589d7fb3cc057b5e5d81fa1a12e25ee9912ad3b2`

## Load

```python
import pandas as pd
pd.read_csv("analytics/nasa-cmapss/train_FD001.txt", sep=r"\s+", header=None)
```

## Notes

The articles read train_FD001.txt, RUL_FD001.txt and train_FD003.txt. fetch.py extracts all subsets from the PCoE mirror's nested zip.

## Used by

- [Ordinal Models and Decision Policies for Predictive Maintenance as an Alternative to Estimating RUL…](https://medium.com/@kyle-t-jones/ordinal-models-and-decision-policies-for-predictive-maintenance-as-an-alternative-to-estimating-rul-843a577540f1)
- [Predictive Maintenance with Time Series in Python using PCA, Statistics and LSTMs](https://medium.com/@kyle-t-jones/predictive-maintenance-with-time-series-in-python-using-pca-statistics-and-lstms-430aa8e79fc5)
