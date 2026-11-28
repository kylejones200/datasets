# UCR time series classification archive, ECG200 and ArrowHead

Not hosted here. Download from the original source with `python scripts/fetch.py ucr-time-series-archive`.

| | |
|---|---|
| Coverage | ECG200 100 train and 100 test series of length 96; ArrowHead 36 train and 175 test series of length 251 |
| Shape | Each zip holds TRAIN and TEST splits as .txt, .arff and .ts |
| Source | Dau et al., The UCR Time Series Archive (2018), served by timeseriesclassification.com |
| Source URL | https://www.timeseriesclassification.com/ |
| License | Free for research use with citation of the archive |
| Refresh | python scripts/fetch.py ucr-time-series-archive |

## Files

- `ECG200.zip`  
  SHA-256 `755937ea37849346ea20033666b19d17345bb039971e8fa33458b16b62c09380`
- `ArrowHead.zip`  
  SHA-256 `790a51e664c347df1e931ffc63afc93b1e718ff75c146e7a2d5c669e51b037c4`

## Load

```python
import pandas as pd
from tslearn.datasets import UCR_UEA_datasets
X_tr, y_tr, X_te, y_te = UCR_UEA_datasets().load_dataset("ECG200")
```

## Notes

The articles load these through tslearn (ECG200) and tsai get_UCR_data (ArrowHead), which download the same archive files.

## Used by

- TSAI for Time Series Analysis and Deep Learning with Python (draft)
- [tslearn for Time Series Analysis with DTW and Clustering with Python](https://medium.com/@kyle-t-jones/tslearn-for-time-series-analysis-with-dtw-and-clustering-with-python-b8acc709a8d8)
