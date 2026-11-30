"""Location configuration, time-zone edge cases and API quota handling."""
from __future__ import annotations

import pandas as pd
import pytest

from src.config import load_locations
from src.data_collection.openmeteo import QuotaExceededError, _rate_limit_delay
from src.preprocessing.aggregate import expected_hours, hourly_to_monthly
from tests.test_data_processing import _hourly_frame


def test_all_locations_valid():
    import zoneinfo
    for key, loc in load_locations().items():
        assert -90 <= loc.latitude <= 90 and -180 <= loc.longitude <= 180, key
        zoneinfo.ZoneInfo(loc.timezone)  # raises for unknown zones
        assert loc.display_hu


@pytest.mark.parametrize("tz", ["Europe/Moscow", "America/New_York", "Europe/London", "Europe/Budapest"])
def test_expected_hours_cover_all_utc_hours(tz):
    months = pd.period_range("1950-01", "2026-10", freq="M")
    exp = expected_hours(months, tz)
    total_utc = (pd.Timestamp("2026-11-01").tz_localize(tz) - pd.Timestamp("1950-01-01").tz_localize(tz))
    assert exp.sum() == total_utc / pd.Timedelta(hours=1)   # no hour lost or double-counted
    assert set((exp - months.days_in_month * 24).unique()) <= {-1, 0, 1}


def test_midnight_dst_transition_moscow_1981():
    # USSR DST 1981: clocks jumped at local midnight on 1 April (00:00 did not exist).
    exp = expected_hours(pd.PeriodIndex(["1981-03", "1981-04", "1981-09", "1981-10"], freq="M"), "Europe/Moscow")
    assert list(exp) == [744, 719, 721, 744]
    hourly = _hourly_frame("1981-02-27 00:00", "1981-05-02 00:00")
    monthly, _ = hourly_to_monthly(hourly, "Europe/Moscow", latitude=55.76)
    assert monthly.loc[pd.Period("1981-04", "M"), "n_hours_expected"] == 719
    assert monthly.loc[pd.Period("1981-04", "M"), "precip_total"] == pytest.approx(0.1 * 719)


def test_rate_limit_handling():
    assert _rate_limit_delay("Minutely API request limit exceeded. Please try again in one minute.", 1) >= 60
    assert _rate_limit_delay("Hourly API request limit exceeded. Please try again in the next hour.", 1) >= 600
    with pytest.raises(QuotaExceededError, match="tomorrow"):
        _rate_limit_delay("Daily API request limit exceeded. Please try again tomorrow.", 1)


def test_coordinate_formatting():
    from src.evaluation.cross_location import _coord_hu
    from src.visualization.dashboard import fmt_coord
    assert fmt_coord(40.75, -74.0) == "40,75° É, 74,00° Ny"
    assert fmt_coord(47.75, 23.0) == "47,75° É, 23,00° K"
    assert _coord_hu(40.75, -74.0) == "40,75° É, 74,00° Ny"
