"""Check that bundled files exist and load, and optionally that their raw URLs resolve.

Usage:
    python scripts/check.py [--remote] [--generators]

--generators reruns every synthetic generate.py in a temporary copy and checks
that it reproduces the hosted files: same rows, columns and text, and numbers
equal to a relative tolerance of 1e-9. (Byte equality is too strict across
machines: numpy's exp and log can differ in the last digit by CPU.)
"""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/kylejones200/datasets/main"


def load(path: Path) -> int:
    if path.suffix == ".parquet":
        return len(pd.read_parquet(path))
    if path.suffix == ".xlsx":
        return len(pd.read_excel(path))
    if path.suffix == ".csv":
        skip = 4 if path.name.startswith("Net_generation_") else 0
        return len(pd.read_csv(path, skiprows=skip))
    return path.stat().st_size and 1


def main(remote: bool) -> int:
    failures = 0
    for ds in yaml.safe_load((ROOT / "catalog.yaml").read_text())["datasets"]:
        if ds["hosting"] not in ("snapshot", "derived"):
            continue
        for f in ds["files"]:
            rel = f"{ds['domain']}/{ds['id']}/{f}"
            p = ROOT / rel
            try:
                n = load(p)
                want = ds.get("sha256", {}).get(f)
                if want and hashlib.sha256(p.read_bytes()).hexdigest() != want:
                    raise ValueError("SHA-256 differs from catalog.yaml")
                msg = f"ok    {rel}  ({n:,} rows)"
                if remote:
                    req = urllib.request.Request(f"{RAW}/{rel}", method="HEAD")
                    code = urllib.request.urlopen(req, timeout=30).status
                    msg += f"  HTTP {code}"
                print(msg)
            except Exception as e:  # noqa: BLE001
                failures += 1
                print(f"FAIL  {rel}  {e}")
    return 1 if failures else 0


def same(a: Path, b: Path) -> bool:
    if hashlib.sha256(a.read_bytes()).digest() == hashlib.sha256(b.read_bytes()).digest():
        return True
    import numpy as np

    x, y = pd.read_csv(a), pd.read_csv(b)
    if x.shape != y.shape or list(x.columns) != list(y.columns):
        return False
    for c in x.columns:
        if pd.api.types.is_numeric_dtype(x[c]) and pd.api.types.is_numeric_dtype(y[c]):
            if not np.allclose(x[c], y[c], rtol=1e-9, atol=1e-12, equal_nan=True):
                return False
        elif not x[c].astype(str).equals(y[c].astype(str)):
            return False
    return True


def generators() -> int:
    failures = 0
    for ds in yaml.safe_load((ROOT / "catalog.yaml").read_text())["datasets"]:
        if "generate.py" not in ds.get("files", []):
            continue
        src = ROOT / ds["domain"] / ds["id"]
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / ds["id"]
            shutil.copytree(src, work, ignore=shutil.ignore_patterns("*.csv", "*.npy"))
            run = subprocess.run([sys.executable, "generate.py"], cwd=work, capture_output=True, text=True,
                                 env={**os.environ, "MPLBACKEND": "Agg"}, timeout=600)
            bad = [f for f in ds["files"] if f != "generate.py" and (not (work / f).exists() or
                   not same(work / f, src / f))]
            if run.returncode or bad:
                failures += 1
                print(f"FAIL  {ds['domain']}/{ds['id']}  " + (run.stderr.strip().splitlines() or ["?"])[-1]
                      if run.returncode else f"FAIL  {ds['domain']}/{ds['id']}  differs: {', '.join(bad)}")
            else:
                print(f"ok    {ds['domain']}/{ds['id']}  reproduces {len(ds['files']) - 1} file(s)")
    return failures


if __name__ == "__main__":
    rc = main("--remote" in sys.argv)
    if "--generators" in sys.argv:
        rc = 1 if generators() else rc
    sys.exit(rc)
