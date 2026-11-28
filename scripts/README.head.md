# datasets

Shared data for Kyle Jones's [Medium articles](https://medium.com/@kyle-t-jones) and the ML for Power & Utilities (ml4u) work. One folder per dataset, grouped by domain. Each folder's README gives the source, license, coverage, a one-line loader and the articles that use it.

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/kylejones200/datasets/main"
egrid = pd.read_parquet(f"{BASE}/power/egrid-plants-1996-2023/egrid_all_plants_1996-2023.parquet")
```

<<<<<<< HEAD
[Run the Dickey–Fuller example](examples/eia-adf/) with a fixed EIA snapshot and a numerical check.

**Link** datasets live only at their original source; `python scripts/fetch.py <id>` downloads them and warns if the download no longer matches the recorded version. **Snapshot** datasets are copies of the exact version an article used, kept because the source revises its data or has no stable URL. **Derived** datasets were built from sources (stacked, joined, extracted, compiled or synthetic), so there is nothing upstream to link to. **Pending** datasets have a known source and are not added yet. Every hosted file carries a SHA-256 in `catalog.yaml`.
=======
**Link** datasets live only at their original source; `python scripts/fetch.py <id>` downloads them and warns if the download no longer matches the recorded version. **Snapshot** datasets are copies of the exact version an article used, kept because the source revises its data or has no stable URL. **Derived** datasets were built from sources (stacked, joined, extracted, compiled or synthetic), so there is nothing upstream to link to. **Pending** datasets have a known source and are not added yet. Every hosted file carries a SHA-256 in `catalog.yaml`. Each synthetic dataset ships the `generate.py` that rebuilds it from the article's own data code, copied verbatim from the article with a fixed seed; `python scripts/check.py --generators` confirms that every generator reproduces its files byte for byte.
>>>>>>> 0d3c7f9 (Classify the 107 synthetic-flagged articles; add 13 real sources and 70 generators)

Code in this repo is MIT licensed. Each dataset keeps its own license, listed in its folder.

To add or change a dataset, edit `catalog.yaml` and run `python scripts/build.py`. `python scripts/check.py` confirms that every hosted file loads and matches its checksum; add `--remote` to test the raw URLs.
