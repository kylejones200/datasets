# Synthetic data for "Time Series Analysis with Hugging Face"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | two_class_series.csv 100 rows x 51 columns |
| Source | Article code, copied verbatim from the Medium export |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/time-series-hugging-face/generate.py |

## Files

- `two_class_series.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-hugging-face/two_class_series.csv)  
  SHA-256 `12f87c443da4548a027b5a2c0dee35a3d585b615bb503f560186b26cbb30abf3`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-hugging-face/generate.py)  
  SHA-256 `540ea1ea9f39c12195469f0fdf3969e8226a3353ab14fb7e7fb1d1689372df6e`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/time-series-hugging-face/two_class_series.csv")
```

## Used by

- Time Series Analysis with Hugging Face (draft)
