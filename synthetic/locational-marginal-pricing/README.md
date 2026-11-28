# Synthetic data for "Locational Marginal Pricing for Arbitrage in Power Markets"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | node_lmp_24h.csv 24 rows x 6 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/locational-marginal-pricing-for-arbitrage-in-power-markets-54628ab01a4f |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/locational-marginal-pricing/generate.py |

## Files

- `node_lmp_24h.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/locational-marginal-pricing/node_lmp_24h.csv)  
  SHA-256 `296b29e1e756a2bf28c33a024105fc58ff49ad68aa12a1b7d84da8053414c565`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/locational-marginal-pricing/generate.py)  
  SHA-256 `f84d7ce2f5978957630218e4952bd17c6baf83888db73f0b9e7c15bc6efbb94f`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/locational-marginal-pricing/node_lmp_24h.csv")
```

## Used by

- [Locational Marginal Pricing for Arbitrage in Power Markets](https://medium.com/@kyle-t-jones/locational-marginal-pricing-for-arbitrage-in-power-markets-54628ab01a4f)
