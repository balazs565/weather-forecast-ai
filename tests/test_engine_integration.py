"""Integration tests against the real trained artifacts (skipped if the pipeline has not been run)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src.config import ARTIFACTS_DIR, load_locations

TRAINED = [k for k in load_locations() if (ARTIFACTS_DIR / k / "manifest.json").exists()]
pytestmark = pytest.mark.skipif(not TRAINED, reason="trained artifacts not available; run the pipeline first")


@pytest.fixture(scope="module", params=TRAINED or ["none"])
def engine(request):
    from src.forecasting.engine import ForecastEngine
    return ForecastEngine.load(request.param)


def test_issue_month_is_latest_complete_month(engine):
    monthly = engine.fb.monthly
    last = monthly[engine.ctx.cfg["targets"]].dropna().index[-1]
    assert engine.issue_month == last


def test_august_2027_example(engine):
    res = engine.forecast_target(2027, 8)
    assert res.horizon == engine.horizon_for(2027, 8)
    assert res.horizon == (pd.Period("2027-08", "M") - engine.issue_month).n
    if res.horizon > engine.max_horizon:
        pytest.skip("Data are newer than expected; August 2027 is beyond the validated horizon")
    t = res.table
    assert res.status == "forecast"
    assert set(t.variable) == set(engine.ctx.cfg["targets"])
    assert {"xgboost", "lstm", "clim_30"} <= set(t.model)
    assert len(t) == 4 * len(engine.available_models)
    assert t.pred.notna().all()
    assert (t.lo <= t.hi).all()
    assert (t[t.variable == "precip_total"][["pred", "lo"]] >= 0).all().all()
    day = engine.fb.max_daylight(np.array([engine.issue_index + res.horizon]))[0]
    assert (t[t.variable == "sunshine_total"][["pred", "hi"]] <= day + 1e-9).all().all()
    # August temperature should be a summer value for this climate
    assert 15 < float(t[(t.variable == "temp_mean") & (t.model == "xgboost")].pred.iloc[0]) < 30


def test_forecast_all_dimensions(engine):
    fc = engine.forecast_all()
    assert len(fc) == 18 * 4 * len(engine.available_models)
    assert set(fc.horizon) == set(range(1, 19))


def test_unsupported_horizons_are_flagged(engine):
    issue = engine.issue_month
    beyond = issue + 24
    res = engine.forecast_target(beyond.year, beyond.month)
    assert res.status == "extended" and res.warnings
    assert set(res.table.model) == {"clim_30", "trend_30", "clim_all"}   # no ML beyond validated range
    far = issue + 100
    assert engine.forecast_target(far.year, far.month).status == "out_of_range"
    past = issue - 5
    obs = engine.forecast_target(past.year, past.month)
    assert obs.status == "observed" and len(obs.table) == 4


def test_artifact_feature_compatibility(engine):
    for (name, var), m in engine.models.items():
        if name == "xgboost":
            X, _ = engine.fb.xgb_design(var, np.array([engine.issue_index]), m.window)
            assert list(X.columns) == m.feature_names
        else:
            _, names = engine.fb.sequence_channels()
            assert names == m.channel_names
