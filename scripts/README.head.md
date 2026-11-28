# datasets

Shared data for Kyle Jones's [Medium articles](https://medium.com/@kyle-t-jones) and the ML for Power & Utilities (ml4u) work. One folder per dataset, grouped by domain. Each folder's README gives the source, license, coverage, a one-line loader and the articles that use it.

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/kylejones200/datasets/main"
egrid = pd.read_parquet(f"{BASE}/power/egrid-plants-1996-2023/egrid_all_plants_1996-2023.parquet")
```

**Bundled** datasets are committed here. **Fetch** datasets are not redistributed because their licenses do not allow it; run `python scripts/fetch.py <id>` to download them from the original source. **Pending** datasets have a known source and are not added yet.

Code in this repo is MIT licensed. Each dataset keeps its own license, listed in its folder.

To add or change a dataset, edit `catalog.yaml` and run `python scripts/build.py`. `python scripts/check.py` confirms that every bundled file exists, that every file loads, and that the raw URLs resolve.
