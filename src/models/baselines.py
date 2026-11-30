"""Model A: historical climatology baselines (no fitting, only data available at issue time).

* clim_all : mean of all previous years of the target calendar month (since 1950)
* clim_30  : mean of the most recent 30 observed years of the target calendar month
             (WMO-style 30-year normal, updated every month)
* trend_30 : OLS linear trend through the same 30 values, extrapolated to the target year
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src.features.build import FeatureBuilder
from src.models.constraints import enforce_limits

BASELINES = ("clim_all", "clim_30", "trend_30")


def baseline_predictions(fb: FeatureBuilder, issues: np.ndarray, horizons: list[int]) -> pd.DataFrame:
    rows = []
    issues = np.asarray(issues)
    for var in fb.targets:
        for h in horizons:
            tb = fb.target_block(var, issues, h)
            daylight = fb.max_daylight(issues + h) if var == "sunshine_total" else None
            for name in BASELINES:
                rows.append(pd.DataFrame({
                    "issue_index": issues, "target_index": issues + h, "horizon": h,
                    "variable": var, "model": name,
                    "pred": enforce_limits(var, tb[name], daylight),
                    "obs": tb["obs"], "std30": tb["std30"], "clim_30": tb["clim_30"],
                }))
    return pd.concat(rows, ignore_index=True)
