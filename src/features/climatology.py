"""Leakage-free climatology statistics.

All statistics are computed on the *same calendar month* sub-series and only use values at or
before an anchor index ``j``: ``x[j], x[j-12], x[j-24], ...``. For a forecast issued at month
``t`` for target month ``t+h``, the anchor is the most recent occurrence of the target calendar
month that is already observed::

    k0 = ceil(h / 12)          # years between anchor and target
    j  = t + h - 12 * k0       # j <= t, so only information available at issue time is used
"""
from __future__ import annotations

import math

import numpy as np


def anchor_index(t: np.ndarray | int, h: int) -> np.ndarray | int:
    k0 = math.ceil(h / 12)
    return t + h - 12 * k0


def years_ahead(h: int) -> int:
    return math.ceil(h / 12)


def same_month_stats(x: np.ndarray, window: int = 30, min_years: int = 10) -> dict[str, np.ndarray]:
    """Rolling same-calendar-month statistics anchored at each index (inclusive of the anchor).

    Returns arrays of len(x):
      mean30, std30, count30  - mean/SD of the last ``window`` same-month values (>= min_years)
      mean_all                - mean of all same-month values up to the anchor (>= min_years)
      slope30                 - OLS slope (units per year) over the same 30-year window
      mbar30                  - mean "years before the anchor" of the values used (for trend extrapolation)
    """
    x = np.asarray(x, dtype=float)
    n = len(x)
    out = {k: np.full(n, np.nan) for k in ("mean30", "std30", "count30", "mean_all", "slope30", "mbar30")}
    for phase in range(12):
        idx = np.arange(phase, n, 12)
        y = x[idx]
        for i in range(len(y)):
            lo = max(0, i - window + 1)
            seg = y[lo:i + 1]
            back = np.arange(i - lo, -1, -1, dtype=float)  # years before anchor for each element
            ok = ~np.isnan(seg)
            cnt = int(ok.sum())
            out["count30"][idx[i]] = cnt
            all_vals = y[:i + 1]
            if (~np.isnan(all_vals)).sum() >= min_years:
                out["mean_all"][idx[i]] = np.nanmean(all_vals)
            if cnt < min_years:
                continue
            v, b = seg[ok], back[ok]
            out["mean30"][idx[i]] = v.mean()
            out["std30"][idx[i]] = v.std(ddof=1)
            out["mbar30"][idx[i]] = b.mean()
            # slope with respect to calendar year (= -back)
            u = -b
            uc = u - u.mean()
            denom = (uc ** 2).sum()
            out["slope30"][idx[i]] = ((uc * (v - v.mean())).sum() / denom) if denom > 0 else 0.0
    return out


def trailing_anomalies(x: np.ndarray, stats: dict[str, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    """Anomaly of each month w.r.t. the climatology of the *previous* years only.

    a[s] = x[s] - mean30[s-12]; standardized sa[s] = a[s] / std30[s-12].
    Uses only data before month s (plus s itself), so it is safe to use as an input feature.
    """
    x = np.asarray(x, dtype=float)
    prior_mean = np.full_like(x, np.nan)
    prior_std = np.full_like(x, np.nan)
    prior_mean[12:] = stats["mean30"][:-12]
    prior_std[12:] = stats["std30"][:-12]
    anom = x - prior_mean
    with np.errstate(invalid="ignore", divide="ignore"):
        std_anom = anom / prior_std
    return anom, std_anom


def baseline_forecasts(stats: dict[str, np.ndarray], t: np.ndarray, h: int) -> dict[str, np.ndarray]:
    """Climatological baseline forecasts for target t+h issued at t (vectorised over t)."""
    j = anchor_index(t, h)
    k0 = years_ahead(h)
    valid = j >= 0
    jj = np.where(valid, j, 0)

    def pick(arr):
        return np.where(valid, arr[jj], np.nan)

    mean30, slope, mbar = pick(stats["mean30"]), pick(stats["slope30"]), pick(stats["mbar30"])
    return {
        "clim_all": pick(stats["mean_all"]),
        "clim_30": mean30,
        # Linear trend fitted to the same 30 values, extrapolated to the target year.
        "trend_30": mean30 + slope * (k0 + mbar),
        "std30": pick(stats["std30"]),
        "slope30": slope,
    }
