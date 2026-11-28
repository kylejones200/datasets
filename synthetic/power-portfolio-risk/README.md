# Synthetic data for "Preventing Catastrophic Losses in Real-Time Risk Management for Power Portfolios"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | price_history.csv 252 rows x 4 columns; positions.csv 3 rows x 3 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/preventing-catastrophic-losses-in-real-time-risk-management-for-power-portfolios-29d634748882 |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/power-portfolio-risk/generate.py |

## Files

- `price_history.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-portfolio-risk/price_history.csv)  
  SHA-256 `4fa8f7addf9a3f04ec164c1ac2dbbe2f0c1e1789e388dff014e479bcf46f0228`
- `positions.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-portfolio-risk/positions.csv)  
  SHA-256 `cb82ddaf6ce3f51671852ed1c86ea26e31d741e19118f644f82f05626a850d79`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-portfolio-risk/generate.py)  
  SHA-256 `a2f8d624864490552675296c82bbd8605d9f4cedf92a744689d82e61bafd84d4`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/power-portfolio-risk/price_history.csv")
```

## Used by

- [Preventing Catastrophic Losses in Real-Time Risk Management for Power Portfolios](https://medium.com/@kyle-t-jones/preventing-catastrophic-losses-in-real-time-risk-management-for-power-portfolios-29d634748882)
