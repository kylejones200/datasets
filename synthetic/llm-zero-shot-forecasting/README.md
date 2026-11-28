# Synthetic data for "Large Language Models (LLMs) as Zero-Shot Forecasters for Time Series"

Built from sources, so there is no upstream file to link to. Synthetic. generate.py reruns the article's own data code with a fixed seed; no upstream source exists.

| | |
|---|---|
| Shape | trend_series.csv 50 rows x 2 columns |
| Source | Article code, copied verbatim from the Medium export |
| License | MIT |
| First committed | 2026-11-27 in kylejones200/datasets |
| Refresh | python synthetic/llm-zero-shot-forecasting/generate.py |

## Files

- `trend_series.csv` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/llm-zero-shot-forecasting/trend_series.csv)  
  SHA-256 `44c6930c77748299ce206a93f70a02694d96f1b0b18b4a7e344825e9941b2ffb`
- `generate.py` (https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/llm-zero-shot-forecasting/generate.py)  
  SHA-256 `700e3536afbd132f42dbe338b040a51a26e5dd51fecce2feaa464e9f48e918f4`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/kylejones200/datasets/main/synthetic/llm-zero-shot-forecasting/trend_series.csv")
```

## Used by

- Large Language Models (LLMs) as Zero-Shot Forecasters for Time Series (draft)
