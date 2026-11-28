# Dickey–Fuller test on monthly U.S. electricity generation

This companion applies the method from [Dickey-Fuller Test for Stationarity in Time Series with Python](https://medium.com/@kyle-t-jones/dickey-fuller-test-for-stationarity-in-time-series-with-python-4e4bf1953eed) to a later EIA snapshot. The snapshot covers January 2001 through August 2025. The test uses total utility-scale generation across all fuels, in thousand MWh.

Run from the repository root with Python 3.12.

```sh
python -m pip install -r examples/eia-adf/requirements.txt
python examples/eia-adf/replay.py
```

The script downloads the [commit-pinned CSV](https://raw.githubusercontent.com/kylejones200/datasets/4a7ef8307aa2d83a2f373dbb916830021ec464ac/power/eia-net-generation-us-monthly/Net_generation_United_States_all_sectors_monthly.csv) and checks its SHA-256 before it reads any observations. To run offline, pass `--csv /path/to/the/pinned.csv`.

Both tests use an intercept and 12 lagged differences. The second test uses the difference from the same month one year earlier.

| Series | ADF statistic | Regression observations | Unit-root null at 5% |
| --- | ---: | ---: | --- |
| Monthly levels | −1.987667 | 283 | Fail to reject |
| 12-month difference | −5.059704 | 271 | Reject |

The decisions apply to this sample and test specification. The ADF test addresses a unit root. Other properties of stationarity require separate checks.

## Medium update

> Try the test on U.S. monthly electricity generation. The [companion code](https://github.com/kylejones200/datasets/tree/main/examples/eia-adf) uses a fixed EIA snapshot and reports the result for monthly levels and for the change from the same month a year earlier. At the 5% level, the test fails to reject a unit root in monthly levels and rejects it in the 12-month difference.
