"""Generate README.md, catalog.csv and each dataset's README.md from catalog.yaml.

Usage:
    python scripts/build.py [--audit path/to/medium_code_audit.csv]

With --audit, each dataset README lists the Medium articles whose code
references one of the dataset's `match` file names, whose catalog_datasets
column names the dataset, or whose post_id the dataset carries, and the result is cached
in articles.csv so later builds work without the audit file.
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/kylejones200/datasets/main"
AUDIT_COLS = ("data_file_mentions", "dataset_link_candidates", "author_github_links", "other_github_links")


def load_catalog() -> list[dict]:
    return yaml.safe_load((ROOT / "catalog.yaml").read_text())["datasets"]


def match_articles(catalog: list[dict], audit: Path) -> list[dict]:
    rows = list(csv.DictReader(audit.open(encoding="utf-8")))
    out = []
    for ds in catalog:
        pats = [p.lower() for p in ds.get("match", [])]
        for r in rows:
            blob = " | ".join(r.get(c, "") or "" for c in AUDIT_COLS).lower()
            names = {Path(x.strip().rstrip("'")).name for x in blob.split("|") if x.strip()}
            listed = ds["id"] in [x.strip() for x in (r.get("catalog_datasets") or "").split(";")]
            if listed or ds.get("post_id") == r["post_id"] or \
                    any(p in blob if "/" in p else any(p in n for n in names) for p in pats):
                out.append({"dataset": ds["id"], "post_id": r["post_id"], "title": r["title"].replace("\n", " "),
                            "url": r["medium_url"], "status": r["export_status"]})
    return out


def dataset_dir(ds: dict) -> Path:
    return ROOT / ds["domain"] / ds["id"]


def write_dataset_readme(ds: dict, arts: list[dict]) -> None:
    d = dataset_dir(ds)
    d.mkdir(parents=True, exist_ok=True)
    first = ds["files"][0] if ds.get("files") else ""
    url = f"{RAW}/{ds['domain']}/{ds['id']}/{first}"
    lines = [f"# {ds['title']}", ""]
    status = {"link": f"Not hosted here. Download from the original source with `python scripts/fetch.py {ds['id']}`.",
              "snapshot": "Snapshot of the version the articles used. " + ds.get("why_hosted", ""),
              "derived": "Built from sources, so there is no upstream file to link to. " + ds.get("why_hosted", ""),
              "pending": "Not added yet."}[ds["hosting"]]
    lines += [status, ""]
    rows = [("Coverage", ds.get("coverage")), ("Shape", ds.get("shape")), ("Source", ds.get("source")),
            ("Source URL", ds.get("source_url")), ("License", ds.get("license")),
            ("First committed", ds.get("first_committed")), ("Refresh", ds.get("refresh"))]
    lines += ["| | |", "|---|---|"] + [f"| {k} | {v} |" for k, v in rows if v]
    if ds.get("files"):
        lines += ["", "## Files", ""]
        for f in ds["files"]:
            sha = ds.get("sha256", {}).get(f)
            hosted = ds["hosting"] in ("snapshot", "derived")
            lines.append(f"- `{f}`" + (f" ({RAW}/{ds['domain']}/{ds['id']}/{f})" if hosted else "")
                         + (f"  \n  SHA-256 `{sha}`" if sha else ""))
    if ds.get("load"):
        load = ds["load"].strip().replace("URL", f'"{url}"')
        lines += ["", "## Load", "", "```python", "import pandas as pd", load, "```"]
    if ds.get("notes"):
        lines += ["", "## Notes", "", ds["notes"].strip()]
    if arts:
        lines += ["", "## Used by", ""]
        lines += [f"- [{a['title']}]({a['url']})" + (" (draft)" if a["status"] == "Draft" else "")
                  if a["url"] else f"- {a['title']} (draft)" for a in sorted(arts, key=lambda a: a["title"])]
    (d / "README.md").write_text("\n".join(lines) + "\n")


def write_index(catalog: list[dict], arts: list[dict]) -> None:
    count = {}
    for a in arts:
        count[a["dataset"]] = count.get(a["dataset"], 0) + 1
    head = (ROOT / "scripts" / "README.head.md").read_text()
    lines = [head.rstrip(), "", "## Catalog", "",
             "| Domain | Dataset | Hosting | Articles | License |", "|---|---|---|---|---|"]
    for ds in catalog:
        lic = re.split(r"(?<=[a-z0-9)]\.)\s", ds.get("license", ""))[0]
        lines.append(f"| {ds['domain']} | [{ds['title']}]({ds['domain']}/{ds['id']}/) | {ds['hosting']} "
                     f"| {count.get(ds['id'], 0)} | {lic} |")
    (ROOT / "README.md").write_text("\n".join(lines) + "\n")


def write_csv(catalog: list[dict]) -> None:
    keys = ["id", "domain", "title", "hosting", "coverage", "source", "source_url", "license"]
    with (ROOT / "catalog.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys + ["path"])
        w.writeheader()
        for ds in catalog:
            w.writerow({k: ds.get(k, "") for k in keys} | {"path": f"{ds['domain']}/{ds['id']}"})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audit", type=Path)
    args = ap.parse_args()
    catalog = load_catalog()
    cache = ROOT / "articles.csv"
    if args.audit:
        arts = match_articles(catalog, args.audit)
        with cache.open("w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["dataset", "post_id", "title", "url", "status"])
            w.writeheader()
            w.writerows(arts)
    else:
        arts = list(csv.DictReader(cache.open())) if cache.exists() else []
    for ds in catalog:
        write_dataset_readme(ds, [a for a in arts if a["dataset"] == ds["id"]])
    write_index(catalog, arts)
    write_csv(catalog)
    print(f"{len(catalog)} datasets, {len(arts)} article links")


if __name__ == "__main__":
    main()
