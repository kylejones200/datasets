# Synthetic data for "Linear Algebra for Fast Inference: Converting Models to Matrix Operations"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | logistic_train.csv 100 rows x 4 columns |
| Source | Article code, copied verbatim from the Medium export; seed 42 added because the article sets none |
| Source URL | https://medium.com/@kyle-t-jones/linear-algebra-for-fast-inference-converting-models-to-matrix-operations-9c2be3979711 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/linear-algebra-fast-inference/generate.py |

## Files

- `logistic_train.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/linear-algebra-fast-inference/logistic_train.csv)  
  SHA-256 `25cd6704d269e2f64a38177f46d87ebf4af812632274d2f6001db949db7acf7b`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/linear-algebra-fast-inference/generate.py)  
  SHA-256 `dc30a14850735eb94a21ec133188f35995027276741b655b9d7fea268ddab330`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/linear-algebra-fast-inference/logistic_train.csv")
```

## Used by

- [Linear Algebra for Fast Inference: Converting Models to Matrix Operations](https://medium.com/@kyle-t-jones/linear-algebra-for-fast-inference-converting-models-to-matrix-operations-9c2be3979711)
