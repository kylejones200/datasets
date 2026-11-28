# Synthetic Bakken-style density log for the mud-window tutorial

Built from sources, so there is no upstream file to link to. Synthetic. No upstream source exists.

| | |
|---|---|
| Coverage | 2,600 to 3,350 m at 0.5 m |
| Shape | 1,501 rows (DEPTH m, RHOB g/cc, GR API, NPHI fraction, WELL) |
| Source | Synthetic. Built to match the article's depth range and density story, not taken from NDIC. |
| Source URL | https://github.com/kylejones200/using-stress-polygons-explain-your-mud-window |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/using-stress-polygons-explain-your-mud-window |
| Refresh | Static. |

## Files

- `well_logs.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/stress-polygons-well-logs/well_logs.csv)  
  SHA-256 `f0a1ef76e6eb463812cfadf7b6dff09f6798f19d53f115c296f3c2f97c32e4c3`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/stress-polygons-well-logs/well_logs.csv")
```

## Used by

- [Using Stress Polygons Explain Your Mud Window, a Python Workflow for Drilling](https://medium.com/@kyle-t-jones/using-stress-polygons-explain-your-mud-window-a-python-workflow-for-drilling-da7da7bf4987)
