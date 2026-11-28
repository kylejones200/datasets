"""Verify the data and replay the monthly EIA generation ADF example."""
import argparse
import hashlib
import io
import math
from pathlib import Path
from urllib.request import urlopen

import pandas as pd
from statsmodels.tsa.stattools import adfuller

DATA_URL = (
    "https://raw.githubusercontent.com/kylejones200/datasets/"
    "4a7ef8307aa2d83a2f373dbb916830021ec464ac/"
    "power/eia-net-generation-us-monthly/"
    "Net_generation_United_States_all_sectors_monthly.csv"
)
DATA_SHA256 = "f0feeaa5fe103c0587734453225b3ff98a9eebe1617abecc8194f3e1d6e047ef"
COLUMN = "all fuels (utility-scale) thousand megawatthours"
LAGS = 12
ALPHA = 0.05


def load_generation(data: bytes) -> pd.Series:
    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != DATA_SHA256:
        raise ValueError(f"EIA snapshot checksum mismatch: {actual_hash}")

    frame = pd.read_csv(io.BytesIO(data), skiprows=4, usecols=["Month", COLUMN])
    frame["Month"] = pd.to_datetime(frame["Month"], format="%b %Y")
    return frame.set_index("Month")[COLUMN].sort_index()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Use a local copy of the pinned EIA CSV")
    args = parser.parse_args()
    if args.csv is None:
        with urlopen(DATA_URL, timeout=30) as response:
            data = response.read()
    else:
        data = args.csv.read_bytes()

    levels = load_generation(data)
    cases = (
        ("Monthly levels", levels, -1.987667, 283, False),
        ("12-month difference", levels.diff(12).dropna(), -5.059704, 271, True),
    )
    for label, series, expected_statistic, expected_nobs, expected_reject in cases:
        statistic, p_value, lags, nobs, _ = adfuller(
            series, maxlag=LAGS, regression="c", autolag=None
        )
        reject = p_value < ALPHA
        if (
            not math.isclose(statistic, expected_statistic, rel_tol=0, abs_tol=1e-5)
            or (lags, nobs, reject) != (LAGS, expected_nobs, expected_reject)
        ):
            raise SystemExit(
                f"{label}: unexpected ADF result "
                f"(statistic={statistic:.6f}, p={p_value:.6f}, lags={lags}, n={nobs})"
            )
        decision = "reject" if reject else "fail to reject"
        print(f"{label}: ADF={statistic:.6f}, p={p_value:.6f}, n={nobs}; {decision}")


if __name__ == "__main__":
    main()
