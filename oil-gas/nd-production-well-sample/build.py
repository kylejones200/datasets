"""Build nd_well_sample.parquet: a well-month panel for a fixed sample of Bakken wells.

Usage:
    python oil-gas/nd-production-well-sample/build.py

Reads the NDIC monthly production reports through scripts/fetch.py (same download cache and
SHA-256 manifest as `python scripts/fetch.py nd-production`; ND_CACHE moves the cache).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import fetch  # noqa: E402

# Frozen selection. Changing any value changes the file and its SHA-256 in catalog.yaml.
POOL = "BAKKEN"                 # rows whose Pool is exactly this value
START = "2016-01-01"            # first ReportDate kept
LAST = "2026-09-01"             # last ReportDate kept (latest month published when the file was built)
MIN_PRODUCING_MONTHS = 60       # wells with at least this many months of Oil > 0 between START and LAST
SAMPLE_SIZE = 500               # wells drawn without replacement from the qualifying wells, sorted by API
SEED = 42                       # numpy.random.default_rng seed for the draw
COLUMNS = ["ReportDate", "API_WELLNO", "WellName", "Company", "County", "FieldName", "Pool",
           "Oil", "Wtr", "Days", "Runs", "Gas", "GasSold", "Lat", "Long"]
OUT = HERE / "nd_well_sample.parquet"


def main() -> None:
    df = fetch.nd_monthly(columns=COLUMNS)
    df["ReportDate"] = pd.to_datetime(df["ReportDate"])
    df = df[(df["Pool"] == POOL) & (df["ReportDate"] >= START) & (df["ReportDate"] <= LAST)]
    producing = df[df["Oil"] > 0].groupby("API_WELLNO")["ReportDate"].nunique()
    qualifying = np.sort(producing[producing >= MIN_PRODUCING_MONTHS].index.to_numpy())
    chosen = np.random.default_rng(SEED).choice(qualifying, size=SAMPLE_SIZE, replace=False)
    out = df[df["API_WELLNO"].isin(set(chosen))][COLUMNS].copy()
    num = ["Oil", "Wtr", "Days", "Runs", "Gas", "GasSold", "Lat", "Long"]
    out[num] = out[num].apply(pd.to_numeric, errors="coerce").astype("float64")
    out = out.sort_values(["API_WELLNO", "ReportDate"], kind="mergesort").reset_index(drop=True)
    out["Cumulative_Oil"] = out.groupby("API_WELLNO")["Oil"].cumsum()
    out.to_parquet(OUT, index=False, compression="zstd")
    print(f"{OUT.name}: {len(out):,} rows, {out['API_WELLNO'].nunique()} wells of {len(qualifying):,} qualifying, "
          f"{out['ReportDate'].nunique()} months, {OUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
