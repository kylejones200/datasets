"""Build nd_map_snapshots.parquet: every reporting well at one month per year, with cumulative oil.

Usage:
    python oil-gas/nd-production-map-snapshots/build.py

Reads the NDIC monthly production reports through scripts/fetch.py (same download cache and
SHA-256 manifest as `python scripts/fetch.py nd-production`; ND_CACHE moves the cache).
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import fetch  # noqa: E402

# Frozen selection. Changing any value changes the file and its SHA-256 in catalog.yaml.
FIRST_YEAR = 2016               # a January snapshot for every year from this one
LAST = "2026-09-01"             # latest month published when the file was built; also a snapshot
SNAPSHOTS = [f"{y}-01-01" for y in range(FIRST_YEAR, int(LAST[:4]) + 1)] + [LAST]
COLUMNS = ["ReportDate", "API_WELLNO", "Lat", "Long", "County", "Pool", "Oil"]
OUT = HERE / "nd_map_snapshots.parquet"


def main() -> None:
    df = fetch.nd_monthly(columns=COLUMNS)
    df["ReportDate"] = pd.to_datetime(df["ReportDate"])
    df = df[df["ReportDate"] <= LAST]
    df["Oil"] = pd.to_numeric(df["Oil"], errors="coerce").astype("float64")
    df = df.sort_values(["API_WELLNO", "Pool", "ReportDate"], kind="mergesort")
    # Cumulative oil per well and pool, from the first Excel release (May 2015) through each month.
    df["Cumulative_Oil"] = df.groupby(["API_WELLNO", "Pool"])["Oil"].cumsum()
    out = df[df["ReportDate"].isin(pd.to_datetime(SNAPSHOTS))][COLUMNS + ["Cumulative_Oil"]]
    out = out.sort_values(["ReportDate", "API_WELLNO", "Pool"], kind="mergesort").reset_index(drop=True)
    out.to_parquet(OUT, index=False, compression="zstd")
    print(f"{OUT.name}: {len(out):,} rows, {out['API_WELLNO'].nunique():,} wells, "
          f"{out['ReportDate'].nunique()} snapshots, {OUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
