# Synthetic data for "Microeconometrics for modeling individual level actions"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | ols.csv 5 rows x 2 columns; panel.csv 6 rows x 4 columns; iv.csv 5 rows x 4 columns; logit.csv 5 rows x 3 columns; tobit.csv 5 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/microeconometrics-for-modeling-individual-level-actions-fa5905da7137 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/microeconometrics-individual-actions/generate.py |

## Files

- `ols.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/ols.csv)  
  SHA-256 `14baa03efd718759d5a93dbd049885bc5b4468283198aa4565cd8179a4f1f765`
- `panel.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/panel.csv)  
  SHA-256 `c61f879dd69385e8cc560e62a346b9e4fe61301a15e2080ecb726307c90486dd`
- `iv.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/iv.csv)  
  SHA-256 `29503b0421124a87ede2981074ffa1faff8058f613cc5399cb5d2d8d0fedbbb9`
- `logit.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/logit.csv)  
  SHA-256 `5cff4a7d05e0793fd4dbffcce8e8e71d9af18441da0e69270a3eaa1df6227d83`
- `tobit.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/tobit.csv)  
  SHA-256 `ca75958f4e41c0be55d1788b2d4f61cf75fe374fed47d1b554952bfd76460eb7`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/generate.py)  
  SHA-256 `505710cad419852075173c1c08f874ae140531cbec4536969ebd7cd676df033d`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/microeconometrics-individual-actions/ols.csv")
```

## Used by

- [Microeconometrics for modeling individual level actions](https://medium.com/@kyle-t-jones/microeconometrics-for-modeling-individual-level-actions-fa5905da7137)
