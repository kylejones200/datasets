# Synthetic data for "Predictive Maintenance for Grid Assets: Condition-based maintenance with classification and anomaly..."

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | transformer_scada.csv 2,000 rows x 5 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/predictive-maintenance-for-grid-assets-condition-based-maintenance-with-classification-and-anomaly-689ab3490a11 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/predictive-maintenance-grid-assets/generate.py |

## Files

- `transformer_scada.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/predictive-maintenance-grid-assets/transformer_scada.csv)  
  SHA-256 `bc426eeae97e077301d44773e09b90da375e4d74e9338fe8973888ad776d69f0`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/predictive-maintenance-grid-assets/generate.py)  
  SHA-256 `bdaad72efb85e17487c4af1a32dce40b0940c35d078d30cc484c00e5589cc4a6`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/predictive-maintenance-grid-assets/transformer_scada.csv")
```

## Used by

- [Predictive Maintenance for Grid Assets: Condition-based maintenance with classification and anomaly…](https://medium.com/@kyle-t-jones/predictive-maintenance-for-grid-assets-condition-based-maintenance-with-classification-and-anomaly-689ab3490a11)
