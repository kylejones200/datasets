# Synthetic Bakken-style density log for the mud-window tutorial

Files are in this folder.

| | |
|---|---|
| Coverage | 2,600 to 3,350 m at 0.5 m |
| Shape | 1,501 rows (DEPTH m, RHOB g/cc, GR API, NPHI fraction, WELL) |
| Source | Synthetic. Built to match the article's depth range and density story, not taken from NDIC. |
| Source URL | https://github.com/kylejones200/using-stress-polygons-explain-your-mud-window |
| License | MIT |
| Refresh | Static. |

## Files

- `well_logs.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/stress-polygons-well-logs/well_logs.csv)

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/stress-polygons-well-logs/well_logs.csv")
```

## Used by

- [Using Stress Polygons Explain Your Mud Window, a Python Workflow for Drilling](https://medium.com/@kyle-t-jones/using-stress-polygons-explain-your-mud-window-a-python-workflow-for-drilling-da7da7bf4987)
