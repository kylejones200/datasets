"""Download datasets that this repo points to but does not redistribute.

Usage:
    python scripts/fetch.py <dataset-id> [<dataset-id> ...]
    python scripts/fetch.py --all
"""
from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _get(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as r:
        dest.write_bytes(r.read())
    print(f"{dest.relative_to(ROOT)}  {dest.stat().st_size:,} bytes")


def seg_2016_facies() -> None:
    base = "https://raw.githubusercontent.com/seg/2016-ml-contest/master"
    for f in ("training_data.csv", "validation_data_nofacies.csv",
              "blind_stuart_crawford_core_facies.csv", "facies_vectors.csv"):
        _get(f"{base}/{f}", ROOT / "oil-gas/seg-2016-facies" / f)


def nyt_us_counties() -> None:
    _get("https://raw.githubusercontent.com/nytimes/covid-19-data/master/us-counties-recent.csv",
         ROOT / "analytics/nyt-us-counties/us-counties-recent.csv")


def airline_passengers() -> None:
    _get("https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv",
         ROOT / "analytics/airline-passengers/airline-passengers.csv")


def shel_daily_2019_2022() -> None:
    import yfinance as yf

    df = yf.download("SHEL", start="2019-01-01", end="2022-02-01", auto_adjust=False, progress=False)
    if hasattr(df.columns, "levels"):
        df.columns = df.columns.get_level_values(0)
    dest = ROOT / "finance/shel-daily-2019-2022/shel_2019_2022.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(dest, index_label="Date")
    print(f"{dest.relative_to(ROOT)}  {len(df)} rows")


FETCHERS = {
    "seg-2016-facies": seg_2016_facies,
    "nyt-us-counties": nyt_us_counties,
    "airline-passengers": airline_passengers,
    "shel-daily-2019-2022": shel_daily_2019_2022,
}


def main(argv: list[str]) -> int:
    ids = list(FETCHERS) if argv == ["--all"] else argv
    unknown = [i for i in ids if i not in FETCHERS]
    if not ids or unknown:
        print(__doc__)
        print("Available:", ", ".join(FETCHERS))
        return 1
    for i in ids:
        FETCHERS[i]()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
