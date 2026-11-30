"""Feature generation, climatology statistics and data-leakage prevention."""
from __future__ import annotations

import math

import numpy as np
import pytest

from src.features.build import FeatureBuilder
from src.features.climatology import anchor_index, baseline_forecasts, same_month_stats, trailing_anomalies
from tests.conftest import AUX, TARGETS, make_monthly


@pytest.mark.parametrize("h", [1, 5, 11, 12, 13, 18, 24, 25])
def test_anchor_is_latest_observed_same_month(h):
    t = 500
    j = anchor_index(t, h)
    assert j <= t                       # never in the future of the issue month
    assert (t + h - j) % 12 == 0        # same calendar month as the target
    assert j + 12 > t                   # and the most recent such month
    assert (t + h - j) // 12 == math.ceil(h / 12)


def test_same_month_stats_match_brute_force():
    rng = np.random.default_rng(3)
    x = rng.normal(size=12 * 50)
    st = same_month_stats(x, window=30, min_years=10)
    j = 12 * 40 + 7
    vals = x[j - 12 * np.arange(30)]
    assert st["mean30"][j] == pytest.approx(vals.mean())
    assert st["std30"][j] == pytest.approx(vals.std(ddof=1))
    assert st["mean_all"][j] == pytest.approx(x[j::-12].mean())
    years = -np.arange(30, dtype=float)
    assert st["slope30"][j] == pytest.approx(np.polyfit(years, vals, 1)[0])
    assert np.isnan(st["mean30"][12 * 5])  # fewer than min_years values available


def test_trailing_anomaly_excludes_current_month():
    x = np.arange(12 * 20, dtype=float)
    st = same_month_stats(x, 30, 10)
    anom, _ = trailing_anomalies(x, st)
    s = 12 * 15 + 3
    prior = x[s - 12 * np.arange(1, 16)]
    assert anom[s] == pytest.approx(x[s] - prior.mean())


def test_trend_baseline_extrapolates_linear_signal():
    x = 5 + 0.1 * np.arange(12 * 40) / 12.0   # perfectly linear trend
    st = same_month_stats(x, 30, 10)
    t = np.array([12 * 35])
    for h in (1, 12, 18):
        b = baseline_forecasts(st, t, h)
        assert b["trend_30"][0] == pytest.approx(x[t[0] + h], abs=1e-6)
        assert b["clim_30"][0] < x[t[0] + h]   # the 30-year mean lags a trend


def test_xgb_design_dimensions(builder):
    issues = np.arange(builder.first_valid_issue(), builder.first_valid_issue() + 24)
    for window in (12, 24, 36):
        X, meta = builder.xgb_design("temp_mean", issues, window)
        assert len(X) == len(meta) == len(issues) * 18
        assert sum(c.startswith("temp_mean__lag") for c in X.columns) == window
        assert set(meta.horizon) == set(range(1, 19))
        assert (meta.target_index == meta.issue_index + meta.horizon).all()
    assert not X.isna().any().any()


def test_lstm_array_shapes(builder):
    issues = np.arange(builder.first_valid_issue(), builder.first_valid_issue() + 10)
    arr = builder.lstm_arrays(issues, 24)
    assert arr["X"].shape == (10, 24, len(arr["channel_names"]))
    assert arr["Y"].shape == arr["mask"].shape == (10, 18, 4)
    assert arr["static"].shape == (10, 48)
    assert np.isfinite(arr["X"]).all()


def _perturb_future(monthly, cut):
    m2 = monthly.copy()
    cols = TARGETS + AUX
    m2.iloc[cut + 1:, [m2.columns.get_loc(c) for c in cols]] = m2.iloc[cut + 1:][cols].to_numpy() * 1.7 + 5
    return m2


def test_no_leakage_into_features(monthly):
    """Changing every observation after the issue month must not change any input feature."""
    fb1 = FeatureBuilder(monthly, TARGETS, AUX, latitude=47.79)
    t = fb1.index_of("1995-06")
    fb2 = FeatureBuilder(_perturb_future(monthly, t), TARGETS, AUX, latitude=47.79)
    for var in TARGETS:
        X1, m1 = fb1.xgb_design(var, np.array([t]), 36)
        X2, m2 = fb2.xgb_design(var, np.array([t]), 36)
        np.testing.assert_allclose(X1.to_numpy(), X2.to_numpy(), equal_nan=True)
        np.testing.assert_allclose(m1[["clim_30", "std30", "clim_all", "trend_30"]].to_numpy(),
                                   m2[["clim_30", "std30", "clim_all", "trend_30"]].to_numpy())
        assert not np.allclose(m1.obs.to_numpy(), m2.obs.to_numpy())   # only the targets differ
    a1, a2 = fb1.lstm_arrays(np.array([t]), 36), fb2.lstm_arrays(np.array([t]), 36)
    np.testing.assert_allclose(a1["X"], a2["X"])
    np.testing.assert_allclose(a1["static"], a2["static"])
    np.testing.assert_allclose(a1["clim30"], a2["clim30"])


def test_training_rows_respect_cutoff(builder):
    from src.models.xgb_model import training_rows
    cutoff = builder.index_of("1990-12")
    X, meta = training_rows(builder, "precip_total", 12, builder.first_valid_issue(), cutoff, list(range(1, 19)))
    assert meta.target_index.max() <= cutoff
    assert meta.issue_index.max() < cutoff


def test_horizon_calculation():
    import pandas as pd
    issue = pd.Period("2026-10", "M")
    target = pd.Period("2027-08", "M")
    assert (target - issue).n == 10
    fb = FeatureBuilder(make_monthly("1950-01", "2026-10"), TARGETS, AUX, latitude=47.79)
    assert fb.period(fb.last_index) == issue
    assert fb.period(fb.last_index + 10) == target
