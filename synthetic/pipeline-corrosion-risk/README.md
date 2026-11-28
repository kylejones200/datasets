# Synthetic data for "Identifying Pipeline Corrosion Risk Using ML for Integrity Management"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | pipeline_joints.csv 5,000 rows x 10 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/identifying-pipeline-corrosion-risk-using-ml-for-integrity-management-f185ffd5e007 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/pipeline-corrosion-risk/generate.py |

## Files

- `pipeline_joints.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-corrosion-risk/pipeline_joints.csv)  
  SHA-256 `8cd963b1fa30474354227bbbcfbbd2c432ed041ea5a2bee598aaa308bbb25fec`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-corrosion-risk/generate.py)  
  SHA-256 `fe0e7c4428487ad62c4259aca75736e139855ae07596c8296e3bcdc18ecf517e`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/pipeline-corrosion-risk/pipeline_joints.csv")
```

## Used by

- [Identifying Pipeline Corrosion Risk Using ML for Integrity Management](https://medium.com/@kyle-t-jones/identifying-pipeline-corrosion-risk-using-ml-for-integrity-management-f185ffd5e007)
