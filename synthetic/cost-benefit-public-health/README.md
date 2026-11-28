# Synthetic data for "Cost-Benefit Analysis in Public Policy"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | program_cashflows.csv 11 rows x 4 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/cost-benefit-analysis-in-public-policy-5d34a0a56163 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/cost-benefit-public-health/generate.py |

## Files

- `program_cashflows.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/cost-benefit-public-health/program_cashflows.csv)  
  SHA-256 `96f3460afa3d30ad074c11caee9574158a5f67da4141197caa2151d4bab84ee9`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/cost-benefit-public-health/generate.py)  
  SHA-256 `2256d69e19eb7e4bffdb17eb0b49818c8a80468587d6824b53cd970b9b567fce`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/cost-benefit-public-health/program_cashflows.csv")
```

## Used by

- [Cost-Benefit Analysis in Public Policy](https://medium.com/@kyle-t-jones/cost-benefit-analysis-in-public-policy-5d34a0a56163)
