"""Download datasets that this repo points to but does not redistribute.

Usage:
    python scripts/fetch.py <dataset-id> [<dataset-id> ...]
    python scripts/fetch.py --all
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _expected() -> dict[str, str]:
    import yaml

    out = {}
    for ds in yaml.safe_load((ROOT / "catalog.yaml").read_text())["datasets"]:
        for f, h in ds.get("sha256", {}).items():
            out[f"{ds['domain']}/{ds['id']}/{f}"] = h
    return out


def _verify(dest: Path) -> None:
    want = _expected().get(dest.relative_to(ROOT).as_posix())
    if not want:
        return
    got = hashlib.sha256(dest.read_bytes()).hexdigest()
    print("   matches the recorded version" if got == want else
          "   WARNING: differs from the recorded version (the source has changed)")


def _get(url: str, dest: Path, quiet: bool = False) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (kylejones200/datasets fetch.py)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        dest.write_bytes(r.read())
    if not quiet:
        print(f"{dest.relative_to(ROOT)}  {dest.stat().st_size:,} bytes")
        _verify(dest)


def _unzip(z: Path, dest: Path) -> None:
    import zipfile

    with zipfile.ZipFile(z) as zf:
        zf.extractall(dest)


def nasa_gistemp_global() -> None:
    _get("https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv",
         ROOT / "analytics/nasa-gistemp-global/GLB.Ts+dSST.csv")


def silso_sunspots_monthly() -> None:
    _get("https://www.sidc.be/SILSO/INFO/snmtotcsv.php", ROOT / "analytics/silso-sunspots-monthly/SN_m_tot_V2.0.csv")


def ucr_time_series_archive() -> None:
    d = ROOT / "analytics/ucr-time-series-archive"
    for name in ("ECG200", "ArrowHead"):
        _get(f"https://www.timeseriesclassification.com/aeon-toolkit/{name}.zip", d / f"{name}.zip")
        _unzip(d / f"{name}.zip", d / name)


def librosa_trumpet_example() -> None:
    _get("https://raw.githubusercontent.com/librosa/data/main/audio/sorohanro_-_solo-trumpet-06.ogg",
         ROOT / "analytics/librosa-trumpet-example/sorohanro_-_solo-trumpet-06.ogg")


def nasa_cmapss() -> None:
    d = ROOT / "analytics/nasa-cmapss"
    _get("https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip",
         d / "CMAPSS.zip")
    _unzip(d / "CMAPSS.zip", d / "raw")
    inner = next((d / "raw").rglob("CMAPSSData.zip"))
    _unzip(inner, d)
    print(f"   extracted train_FD00x.txt, test_FD00x.txt and RUL_FD00x.txt into {d.relative_to(ROOT)}")


def ercot_native_load() -> None:
    """ERCOT_YEARS=2024,2025 picks years (default 2025). ERCOT replaces the current year's file in place."""
    import re

    req = urllib.request.Request("https://www.ercot.com/gridinfo/load/load_hist", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        page = r.read().decode("utf-8", "replace")
    links = {int(y): u for u, y in re.findall(r'href="(https://www\.ercot\.com/files/docs/[^"]*?_(?:L|l)oad_(\d{4})\.zip)"', page)}
    for y in [int(v) for v in os.environ.get("ERCOT_YEARS", "2025").split(",")]:
        dest = ROOT / f"power/ercot-native-load/Native_Load_{y}.zip"
        _get(links[y], dest)
        _unzip(dest, dest.parent)


def eia_elec_bulk() -> None:
    _get("https://www.eia.gov/opendata/bulk/ELEC.zip", ROOT / "power/eia-elec-bulk/ELEC.zip")


FRED_SERIES = ("MORTGAGE30US", "FPCPITOTLZGUSA", "UNRATE", "RSAFS")


def fred_macro_series() -> None:
    for sid in FRED_SERIES:
        _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", ROOT / f"econ/fred-macro-series/{sid}.csv")


def yahoo_equity_prices() -> None:
    import yfinance as yf

    d = ROOT / "finance/yahoo-equity-prices"
    d.mkdir(parents=True, exist_ok=True)
    for name, kw in (("GSPC_2000_2025.csv", dict(tickers="^GSPC", start="2000-01-01", end="2025-01-01")),
                     ("TSLA_5y.csv", dict(tickers="TSLA", period="5y"))):
        df = yf.download(auto_adjust=False, progress=False, **kw)
        if hasattr(df.columns, "levels"):
            df.columns = df.columns.get_level_values(0)
        df.to_csv(d / name, index_label="Date")
        print(f"{(d / name).relative_to(ROOT)}  {len(df)} rows")


ND_BASE = "https://www.dmr.nd.gov/oilgas"
ND_DIR = ROOT / "oil-gas/nd-production"


def nd_monthly(columns: list[str] | None = None):
    """Return the NDIC monthly reports (sheet Oil, May 2015 onward) stacked as published.

    ND_START / ND_END (YYYY-MM) limit the months. ND_CACHE moves the raw-file cache (default mpr/).
    Raw files are checked against mpr_sha256.csv; months published after that manifest was recorded
    are reported as new. columns limits the columns read from each month.
    """
    import re

    import pandas as pd

    req = urllib.request.Request(f"{ND_BASE}/mprindex.asp", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        index = r.read().decode("utf-8", "replace")
    months = sorted(set(re.findall(r'fileName: "(\d{4}_\d{2})\.xlsx"', index)))
    lo = os.environ.get("ND_START", "0000-00").replace("-", "_")
    hi = os.environ.get("ND_END", "9999-99").replace("-", "_")
    months = [m for m in months if lo <= m <= hi]
    cache = Path(os.environ.get("ND_CACHE", ND_DIR / "mpr"))
    manifest = ND_DIR / "mpr_sha256.csv"
    recorded = dict(line.split(",") for line in manifest.read_text().split()[1:]) if manifest.exists() else {}
    changed, new, frames = [], [], []
    for m in months:
        dest = cache / f"{m}.xlsx"
        if not dest.exists():
            _get(f"{ND_BASE}/mpr/{m}.xlsx", dest, quiet=True)
        got = hashlib.sha256(dest.read_bytes()).hexdigest()
        if m not in recorded:
            new.append(m)
        elif recorded[m] != got:
            changed.append(m)
        frames.append(pd.read_excel(dest, sheet_name="Oil", dtype={"API_WELLNO": str}, usecols=columns))
    df = pd.concat(frames, ignore_index=True)
    print(f"NDIC monthly reports: {len(df):,} well-months, {months[0]} to {months[-1]}")
    checked = len(months) - len(new)
    if changed:
        print(f"   WARNING: {len(changed)} month(s) differ from the recorded version:", ", ".join(changed))
    elif checked:
        print(f"   {checked} month(s) match the recorded version")
    if new:
        print(f"   {len(new)} month(s) not in mpr_sha256.csv ({new[0]} to {new[-1]})")
    return df


def nd_production() -> None:
    """Stack the NDIC monthly reports into merged_mpr_data.csv and one row per well into north_dakota_wells.csv."""
    df = nd_monthly()
    df.to_csv(ND_DIR / "merged_mpr_data.csv", index=False)
    wells = (df.sort_values("ReportDate")
             .groupby("API_WELLNO", as_index=False)
             .agg(FileNo=("FileNo", "last"), Company=("Company", "last"), WellName=("WellName", "last"),
                  County=("County", "last"), FieldName=("FieldName", "last"), Pool=("Pool", "last"),
                  Lat=("Lat", "last"), Long=("Long", "last"),
                  FirstReport=("ReportDate", "first"), LastReport=("ReportDate", "last")))
    wells.to_csv(ND_DIR / "north_dakota_wells.csv", index=False)
    print(f"oil-gas/nd-production/merged_mpr_data.csv  {len(df):,} well-months")
    print(f"oil-gas/nd-production/north_dakota_wells.csv  {len(wells):,} wells")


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


def fred_unrate_vintages() -> None:
    key = os.environ.get("FRED_API_KEY")
    if not key:
        raise SystemExit("Set FRED_API_KEY (free at https://fred.stlouisfed.org/docs/api/api_key.html)")
    url = ("https://api.stlouisfed.org/fred/series/observations?series_id=UNRATE"
           f"&realtime_start=1776-07-04&realtime_end=9999-12-31&file_type=json&api_key={key}")
    with urllib.request.urlopen(url, timeout=120) as r:
        obs = json.load(r)["observations"]
    dest = ROOT / "econ/fred-unrate-vintages/unrate_alfred.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w") as fh:
        fh.write("period,vintage_date,unrate\n")
        for o in obs:
            if o["value"] != ".":
                fh.write(f"{o['date']},{o['realtime_start']},{o['value']}\n")
    print(f"{dest.relative_to(ROOT)}  {len(obs):,} revisions")


FETCHERS = {
    "fred-unrate-vintages": fred_unrate_vintages,
    "seg-2016-facies": seg_2016_facies,
    "nyt-us-counties": nyt_us_counties,
    "airline-passengers": airline_passengers,
    "shel-daily-2019-2022": shel_daily_2019_2022,
    "nd-production": nd_production,
    "nasa-gistemp-global": nasa_gistemp_global,
    "silso-sunspots-monthly": silso_sunspots_monthly,
    "ucr-time-series-archive": ucr_time_series_archive,
    "librosa-trumpet-example": librosa_trumpet_example,
    "nasa-cmapss": nasa_cmapss,
    "ercot-native-load": ercot_native_load,
    "eia-elec-bulk": eia_elec_bulk,
    "fred-macro-series": fred_macro_series,
    "yahoo-equity-prices": yahoo_equity_prices,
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
