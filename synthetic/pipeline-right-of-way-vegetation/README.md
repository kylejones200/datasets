# Synthetic data for "Mapping Right-of-Way for Pipeline Management: Looking at Vegetation Patterns with Clustering"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | row_tiles_walkthrough.csv 150 rows x 9 columns; row_tiles.csv 150 rows x 9 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/mapping-right-of-way-for-pipeline-management-looking-at-vegetation-patterns-with-clustering-bf4e2614b24a |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/pipeline-right-of-way-vegetation/generate.py |

## Files

- `row_tiles_walkthrough.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-right-of-way-vegetation/row_tiles_walkthrough.csv)  
  SHA-256 `fdf6159b0c528c680fe04c26d6be17c41dfd48ed85bd44a96095bd32879f8d7e`
- `row_tiles.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-right-of-way-vegetation/row_tiles.csv)  
  SHA-256 `a41341bb94a9b7ad142d7dc5dbd1452dfa4a1f4baa14027944dff5f8047a3da6`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-right-of-way-vegetation/generate.py)  
  SHA-256 `5e5781672fe0cbd01eaf2d79baa28cc3e8f10707338bb8cfc0e10b4c94ff6ea4`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-right-of-way-vegetation/row_tiles_walkthrough.csv")
```

## Used by

- [Mapping Right-of-Way for Pipeline Management: Looking at Vegetation Patterns with Clustering](https://medium.com/@kyle-t-jones/mapping-right-of-way-for-pipeline-management-looking-at-vegetation-patterns-with-clustering-bf4e2614b24a)
