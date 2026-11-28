# Synthetic data for "Inspection Infrastructure for Anomalies in Aerial Images with DINOv2"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | tiles.csv 10,000 rows x 7 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/inspection-infrastructure-for-anomalies-in-aerial-images-with-dinov2-362dfccd288d |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/aerial-inspection-dinov2/generate.py |

## Files

- `tiles.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/aerial-inspection-dinov2/tiles.csv)  
  SHA-256 `ed60b19f2f4eb5c08305906b8cd5532b8612f0211be31d76ee06bb5da0567668`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/aerial-inspection-dinov2/generate.py)  
  SHA-256 `7941ab9879708d4cbac6e95c620f3e3a03dedd50c25e23df111f55a3a48a76e3`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/aerial-inspection-dinov2/tiles.csv")
```

## Notes

generate.py also writes embeddings.npy (10,000 x 384 float32, 15 MB), which is not hosted; run it to rebuild.

## Used by

- [Inspection Infrastructure for Anomalies in Aerial Images with DINOv2](https://medium.com/@kyle-t-jones/inspection-infrastructure-for-anomalies-in-aerial-images-with-dinov2-362dfccd288d)
