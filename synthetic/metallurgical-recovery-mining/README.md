# Synthetic data for "Predicting Metallurgical Recovery for Mining with Machine Learning"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | ore_recovery.csv 1,000 rows x 11 columns |
| Source | Article code, copied verbatim from the Medium export |
| Source URL | https://medium.com/@kyle-t-jones/predicting-metallurgical-recovery-for-mining-with-machine-learning-a54f8f0de66c |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/metallurgical-recovery-mining/generate.py |

## Files

- `ore_recovery.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/metallurgical-recovery-mining/ore_recovery.csv)  
  SHA-256 `af2c241c9013b23925695aa7575d8cc805ada4ded7c6221a96f6c5dca526f5da`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/metallurgical-recovery-mining/generate.py)  
  SHA-256 `a7fa6d18982ed9c2792999c397671c10373f9d444be31cc010262bf71f207c70`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/metallurgical-recovery-mining/ore_recovery.csv")
```

## Used by

- [Predicting Metallurgical Recovery for Mining with Machine Learning](https://medium.com/@kyle-t-jones/predicting-metallurgical-recovery-for-mining-with-machine-learning-a54f8f0de66c)
