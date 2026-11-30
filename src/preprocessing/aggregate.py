"""Hourly -> monthly aggregation with quality control.

Rules (see reports/academic for the rationale):

* Hourly UTC timestamps are converted to the location's local time zone, so calendar months are
  local months. DST is handled by computing the expected number of hours of every local month
  from tz-aware month boundaries (e.g. 743 h in March, 745 h in October for Europe/Bucharest).
* Accumulated variables (precipitation, sunshine duration, radiation) are stamped at the END of
  their accumulation hour by Open-Meteo, so they are attributed to the hour starting 1 h earlier.
* Temperature, wind, humidity, pressure, cloud cover: arithmetic mean of hourly values.
* Precipitation: monthly sum (mm). Sunshine: monthly sum, converted from seconds to hours.
* Physically implausible hourly values are set to missing and counted in the quality report.
* Short gaps (<= 3 h) of instantaneous variables are linearly interpolated.
* A month is kept for a variable only if >= ``min_coverage`` of its expected hours are valid;
  monthly sums are then scaled by expected/valid hours. Otherwise the month is set to missing.
  Missing values are never replaced by fabricated data.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src.data_collection.openmeteo import ACCUMULATED, INSTANTANEOUS

HOURLY_LIMITS = {
    "temp": (-60.0, 60.0),
    "precip": (0.0, 150.0),
    "wind": (0.0, 250.0),
    "sunshine": (0.0, 3600.0),
    "rh": (0.0, 100.0),
    "pressure": (500.0, 1100.0),
    "cloud": (0.0, 100.0),
    "radiation": (0.0, 1400.0),
}

MONTHLY_NAME = {
    "temp": "temp_mean",
    "precip": "precip_total",
    "wind": "wind_mean",
    "sunshine": "sunshine_total",
    "rh": "rh_mean",
    "pressure": "pressure_mean",
    "cloud": "cloud_mean",
    "radiation": "radiation_mean",
}
SUM_VARIABLES = {"precip", "sunshine"}
MAX_INTERPOLATION_HOURS = 3


def apply_hourly_qc(hourly: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Set physically implausible values to NaN. Tiny negative accumulations are rounding noise."""
    out = hourly.copy()
    report = {}
    for col, (lo, hi) in HOURLY_LIMITS.items():
        if col not in out:
            continue
        s = out[col]
        if col in ("precip", "sunshine", "radiation"):
            s = s.mask((s < 0) & (s > -0.05), 0.0)
        bad = (s < lo) | (s > hi)
        report[col] = {"implausible": int(bad.sum()), "missing_raw": int(s.isna().sum())}
        out[col] = s.mask(bad)
    return out, report


def local_month_starts(months: pd.PeriodIndex, tz: str) -> pd.DatetimeIndex:
    """Tz-aware local midnight at the start of each month.

    A few zones switched DST exactly at midnight (e.g. the USSR on 1 April 1981–1984 and 1 October 1981–1983),
    so local midnight can be non-existent or ambiguous. The month then starts at the first local
    instant whose wall-clock date belongs to the new month: non-existent midnights shift forward
    to 01:00, and ambiguous midnights resolve to their first (DST) occurrence.
    """
    naive = pd.DatetimeIndex([p.start_time for p in months])
    return naive.tz_localize(tz, ambiguous=np.ones(len(naive), dtype=bool), nonexistent="shift_forward")


def expected_hours(months: pd.PeriodIndex, tz: str) -> pd.Series:
    starts = local_month_starts(months, tz)
    ends = local_month_starts(months + 1, tz)
    return pd.Series(((ends - starts) / pd.Timedelta(hours=1)).round().astype(int), index=months)


def monthly_daylight_hours(months: pd.PeriodIndex, latitude: float) -> pd.Series:
    """Astronomical upper bound on sunshine (sum of daily day lengths incl. refraction margin).

    Day length from the CBM model of Forsythe et al. (1995) with p = 0.8333° (upper limb +
    refraction), which is the longest physically meaningful definition.
    """
    out = {}
    phi = np.deg2rad(latitude)
    p = np.deg2rad(0.8333)
    for m in months:
        days = pd.date_range(m.start_time, m.end_time.normalize(), freq="D")
        j = days.day_of_year.to_numpy()
        theta = 0.2163108 + 2 * np.arctan(0.9671396 * np.tan(0.00860 * (j - 186)))
        decl = np.arcsin(0.39795 * np.cos(theta))
        arg = (np.sin(p) + np.sin(phi) * np.sin(decl)) / (np.cos(phi) * np.cos(decl))
        daylength = 24 - (24 / np.pi) * np.arccos(np.clip(arg, -1, 1))
        out[m] = float(daylength.sum())
    return pd.Series(out)


def hourly_to_monthly(hourly_utc: pd.DataFrame, tz: str, latitude: float,
                      min_coverage: float = 0.97) -> tuple[pd.DataFrame, dict]:
    if hourly_utc.index.tz is None:
        raise ValueError("Hourly data must have a tz-aware UTC index")
    clean, qc_report = apply_hourly_qc(hourly_utc)

    # Interpolate short interior gaps of instantaneous variables only.
    interpolated = {}
    for col in [c for c in INSTANTANEOUS if c in clean]:
        before = clean[col].isna().sum()
        clean[col] = clean[col].interpolate(limit=MAX_INTERPOLATION_HOURS, limit_area="inside")
        interpolated[col] = int(before - clean[col].isna().sum())

    last_valid_utc = hourly_utc.index[-1]
    series = {}
    for col in clean.columns:
        times = clean.index - pd.Timedelta(hours=1) if col in ACCUMULATED else clean.index
        local = times.tz_convert(tz)
        months = local.tz_localize(None).to_period("M")
        series[col] = pd.Series(clean[col].to_numpy(), index=months)

    all_months = pd.period_range(min(s.index.min() for s in series.values()),
                                 max(s.index.max() for s in series.values()), freq="M")
    exp_hours = expected_hours(all_months, tz)

    monthly = pd.DataFrame(index=all_months)
    coverage = pd.DataFrame(index=all_months)
    for col, s in series.items():
        grouped = s.groupby(level=0)
        count = grouped.count().reindex(all_months, fill_value=0)
        mean = grouped.mean().reindex(all_months)
        cov = count / exp_hours
        coverage[col] = cov
        if col in SUM_VARIABLES:
            value = mean * exp_hours
            if col == "sunshine":
                value = value / 3600.0
        else:
            value = mean
        monthly[MONTHLY_NAME[col]] = value.where(cov >= min_coverage)

    # Drop months that are not finished yet in the data (end after the last valid hour).
    month_end_utc = local_month_starts(all_months + 1, tz).tz_convert("UTC")
    finished = month_end_utc <= last_valid_utc + pd.Timedelta(hours=1)
    # Drop leading months that are not fully covered (the extra UTC day before the start date).
    first_full = coverage.min(axis=1).ge(min_coverage)
    keep = finished & (first_full.cumsum() > 0).to_numpy()
    monthly, coverage = monthly.loc[keep], coverage.loc[keep]

    # Physical plausibility at monthly level.
    max_sun = monthly_daylight_hours(monthly.index, latitude)
    sun_exceed = monthly["sunshine_total"] > max_sun
    monthly.loc[sun_exceed, "sunshine_total"] = max_sun[sun_exceed]
    monthly["max_daylight_hours"] = max_sun
    monthly["n_hours_expected"] = exp_hours.loc[monthly.index]

    outliers = robust_outliers(monthly[[MONTHLY_NAME[c] for c in series]])
    coverage.columns = [f"cov_{c}" for c in coverage.columns]

    report = {
        "hourly_qc": qc_report,
        "interpolated_hours": interpolated,
        "months_total": int(len(monthly)),
        "first_month": str(monthly.index[0]),
        "last_complete_month": str(monthly.index[-1]),
        "months_below_full_coverage": {c: int((coverage[c] < 1.0).sum()) for c in coverage},
        "months_set_missing": {c: int(monthly[c].isna().sum()) for c in monthly.columns
                               if c in MONTHLY_NAME.values()},
        "sunshine_clipped_to_daylight": int(sun_exceed.sum()),
        "robust_outliers_flagged": outliers,
        "min_coverage": min_coverage,
    }
    monthly = monthly.join(coverage)
    monthly.index.name = "month"
    return monthly, report


def robust_outliers(monthly: pd.DataFrame, threshold: float = 5.0) -> list[dict]:
    """Flag (not remove) months whose value deviates > threshold robust SDs from the same-month median.

    Extreme months are physically real and are kept; the list is for manual inspection.
    """
    flagged = []
    cal = monthly.index.month
    for col in monthly.columns:
        for m in range(1, 13):
            s = monthly.loc[cal == m, col].dropna()
            if len(s) < 10:
                continue
            med = s.median()
            mad = 1.4826 * (s - med).abs().median()
            if mad == 0:
                continue
            z = (s - med) / mad
            for idx, val in z[z.abs() > threshold].items():
                flagged.append({"variable": col, "month": str(idx), "value": round(float(s[idx]), 2),
                                "robust_z": round(float(val), 2)})
    return flagged
