# Synthetic data for "Sequential Analysis with Time Series Methods"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | golf_swing.csv 100 rows x 2 columns; wine_spectra.csv 5 rows x 4 columns; chess_moves.csv 3 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/sequential-analysis-time-series/generate.py |

## Files

- `golf_swing.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/sequential-analysis-time-series/golf_swing.csv)  
  SHA-256 `d51514a5147af8eb65fb32ed230b981b35b515070bfeb14bf02c688175517896`
- `wine_spectra.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/sequential-analysis-time-series/wine_spectra.csv)  
  SHA-256 `39ddc180bb36d83503bad0ec86cbbc6229c8bc6912c0b90ebb43c4b4a0f8e077`
- `chess_moves.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/sequential-analysis-time-series/chess_moves.csv)  
  SHA-256 `7c1133f9fda9ad8a96c7efa094077c6e4ab981b720cc7ce598a37f3106477852`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/sequential-analysis-time-series/generate.py)  
  SHA-256 `b470fcc549522d4905939b2350d4ad661d649df31cba94bda85a049b897b67d1`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/sequential-analysis-time-series/golf_swing.csv")
```

## Used by

- Sequential Analysis with Time Series Methods (draft)
