# New York Times COVID-19 cases and deaths by U.S. county (recent 30 days)

Not hosted here. Download from the original source with `python scripts/fetch.py nyt-us-counties`.

| | |
|---|---|
| Coverage | Final 30-day window of the archived NYT series |
| Source | The New York Times, covid-19-data (archived) |
| Source URL | https://github.com/nytimes/covid-19-data |
| License | NYT license, non-commercial use with credit to The New York Times. Not redistributed here. |
| Refresh | python scripts/fetch.py nyt-us-counties |

## Files

- `us-counties-recent.csv`  
  SHA-256 `bd5ae61903103b207e12d96709970ba62ce7ce09a2a62f5a0e1ff6673b14029f`

## Load

```python
import pandas as pd
pd.read_csv("https://raw.githubusercontent.com/nytimes/covid-19-data/master/us-counties-recent.csv")
```

## Used by

- [Basic Data Analysis using Pandas Library in Python](https://medium.com/@kyle-t-jones/basic-data-analysis-using-pandas-library-61ed815b834a)
- Course introduction (draft)
- [Getting to know Pandas for data analytics with Python](https://medium.com/@kyle-t-jones/getting-to-know-pandas-for-data-analytics-with-python-7386da28dd33)
