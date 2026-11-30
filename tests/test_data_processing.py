"""API response processing, monthly aggregation, missing-data handling, QC."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src.data_collection.openmeteo import HOURLY_VARIABLES, DataUnavailableError, _chunk_ranges, parse_hourly_response
from src.preprocessing.aggregate import expected_hours, hourly_to_monthly, monthly_daylight_hours

TZ = "Europe/Bucharest"


def _payload(times, values=None, units=None, utc_offset=0):
    hourly = {"time": times}
    for v in HOURLY_VARIABLES:
        hourly[v.api_name] = values[v.api_name] if values and v.api_name in values else [1.0] * len(times)
    return {"latitude": 47.75, "longitude": 23.0, "elevation": 127.0, "utc_offset_seconds": utc_offset,
            "hourly_units": units or {v.api_name: v.unit for v in HOURLY_VARIABLES}, "hourly": hourly}


def _hourly_frame(start, end, **const):
    idx = pd.date_range(start, end, freq="h", tz="UTC", inclusive="left")
    base = {"temp": 5.0, "precip": 0.1, "wind": 10.0, "sunshine": 1800.0, "rh": 70.0, "pressure": 1000.0,
            "cloud": 50.0, "radiation": 100.0}
    base.update(const)
    return pd.DataFrame({k: np.full(len(idx), v, dtype=float) for k, v in base.items()}, index=idx)


# ------------------------------------------------------------------ API parsing
def test_parse_response_units_and_nulls():
    times = ["2020-01-01T00:00", "2020-01-01T01:00", "2020-01-01T02:00"]
    vals = {"temperature_2m": [1.5, None, 2.5]}
    df, meta = parse_hourly_response(_payload(times, vals))
    assert df.index.tz is not None and str(df.index.tz) == "UTC"
    assert np.isnan(df["temp"].iloc[1]) and df["temp"].iloc[2] == 2.5
    assert meta["grid_latitude"] == 47.75 and meta["units"]["wind"] == "km/h"


def test_parse_response_rejects_wrong_unit():
    units = {v.api_name: v.unit for v in HOURLY_VARIABLES}
    units["wind_speed_10m"] = "m/s"
    with pytest.raises(ValueError, match="Unexpected unit"):
        parse_hourly_response(_payload(["2020-01-01T00:00"], units=units))


def test_parse_response_rejects_irregular_and_local_time():
    with pytest.raises(ValueError, match="regularly spaced"):
        parse_hourly_response(_payload(["2020-01-01T00:00", "2020-01-01T02:00"]))
    with pytest.raises(ValueError, match="UTC"):
        parse_hourly_response(_payload(["2020-01-01T00:00"], utc_offset=7200))


def test_parse_response_without_hourly_block():
    with pytest.raises(DataUnavailableError):
        parse_hourly_response({"latitude": 1, "longitude": 1})


def test_chunk_ranges_cover_period_without_gaps():
    from datetime import date, timedelta
    ranges = _chunk_ranges(date(1949, 12, 31), date(2026, 11, 22), 5)
    assert ranges[0][0] == date(1949, 12, 31) and ranges[-1][1] == date(2026, 11, 22)
    for (a, b), (c, d) in zip(ranges, ranges[1:]):
        assert c == b + timedelta(days=1)


# ------------------------------------------------------------------ aggregation
def test_expected_hours_dst_and_leap_year():
    months = pd.PeriodIndex(["2020-02", "2021-02", "2021-03", "2021-10", "2021-07"], freq="M")
    exp = expected_hours(months, TZ)
    assert list(exp) == [696, 672, 743, 745, 744]


def test_monthly_aggregation_rules():
    hourly = _hourly_frame("2021-02-28 22:00", "2021-05-31 21:00")  # UTC span covering local Mar-May
    monthly, report = hourly_to_monthly(hourly, TZ, latitude=47.79, min_coverage=0.97)
    m = monthly.loc[pd.Period("2021-04", "M")]
    assert m["temp_mean"] == pytest.approx(5.0)
    assert m["precip_total"] == pytest.approx(0.1 * 720)          # sum over 720 local hours
    assert m["sunshine_total"] == pytest.approx(0.5 * 720)        # 1800 s/h -> 0.5 h per hour
    assert monthly.loc[pd.Period("2021-03", "M"), "n_hours_expected"] == 743
    assert report["months_set_missing"]["temp_mean"] == 0


def test_accumulated_values_belong_to_preceding_hour():
    # One precipitation event stamped exactly at local midnight on 1 April (= 21:00 UTC, 31 March, EEST).
    hourly = _hourly_frame("2021-02-28 22:00", "2021-05-31 21:00", precip=0.0)
    hourly.loc[pd.Timestamp("2021-03-31 21:00", tz="UTC"), "precip"] = 10.0
    monthly, _ = hourly_to_monthly(hourly, TZ, latitude=47.79)
    assert monthly.loc[pd.Period("2021-03", "M"), "precip_total"] == pytest.approx(10.0)
    assert monthly.loc[pd.Period("2021-04", "M"), "precip_total"] == pytest.approx(0.0)


def test_missing_data_handling():
    hourly = _hourly_frame("2021-02-28 22:00", "2021-05-31 21:00")
    # April: 10 missing hours of precipitation (coverage 98.6% -> kept, sum rescaled)
    apr = hourly.index[(hourly.index >= pd.Timestamp("2021-04-10", tz="UTC"))][:10]
    hourly.loc[apr, "precip"] = np.nan
    # May: 3 missing days of wind (coverage ~90% -> month set to missing, never invented)
    may = hourly.index[(hourly.index >= pd.Timestamp("2021-05-05", tz="UTC"))][:72]
    hourly.loc[may, "wind"] = np.nan
    # March: 2-hour temperature gap -> interpolated
    mar = hourly.index[(hourly.index >= pd.Timestamp("2021-03-10", tz="UTC"))][:2]
    hourly.loc[mar, "temp"] = np.nan
    monthly, report = hourly_to_monthly(hourly, TZ, latitude=47.79, min_coverage=0.97)
    assert monthly.loc[pd.Period("2021-04", "M"), "precip_total"] == pytest.approx(0.1 * 720)
    assert np.isnan(monthly.loc[pd.Period("2021-05", "M"), "wind_mean"])
    assert monthly.loc[pd.Period("2021-03", "M"), "temp_mean"] == pytest.approx(5.0)
    assert report["interpolated_hours"]["temp"] == 2


def test_implausible_values_removed():
    hourly = _hourly_frame("2021-02-28 22:00", "2021-04-30 21:00")
    hourly.iloc[100, hourly.columns.get_loc("temp")] = 99.0      # impossible temperature
    hourly.iloc[200, hourly.columns.get_loc("precip")] = -5.0    # negative precipitation
    hourly.iloc[300, hourly.columns.get_loc("precip")] = -0.01   # rounding noise -> 0
    monthly, report = hourly_to_monthly(hourly, TZ, latitude=47.79)
    assert report["hourly_qc"]["temp"]["implausible"] == 1
    assert report["hourly_qc"]["precip"]["implausible"] == 1
    assert monthly["temp_mean"].max() < 6


def test_incomplete_last_month_dropped():
    hourly = _hourly_frame("2021-02-28 22:00", "2021-04-15 00:00")
    monthly, report = hourly_to_monthly(hourly, TZ, latitude=47.79)
    assert str(monthly.index[-1]) == "2021-03"
    assert report["last_complete_month"] == "2021-03"


def test_daylight_bound_is_physical():
    months = pd.period_range("2021-01", "2021-12", freq="M")
    day = monthly_daylight_hours(months, 47.79)
    assert day.idxmax() in (pd.Period("2021-06", "M"), pd.Period("2021-07", "M"))
    assert 250 < day.min() < 300 and 450 < day.max() < 500
    assert (day <= months.days_in_month * 24).all()
