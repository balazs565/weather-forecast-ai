"""Training/inference compatibility, output dimensions, reproducibility, plausibility, intervals."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from src.evaluation.intervals import ResidualIntervalCalibrator, apply_intervals
from src.evaluation.metrics import bias, block_bootstrap_skill, coverage, mae, rmse, summarize
from src.models.baselines import baseline_predictions
from src.models.constraints import enforce_limits
from src.models.lstm_model import LSTMForecaster
from src.models.xgb_model import XGBForecaster
from tests.conftest import TARGETS

H = list(range(1, 19))


@pytest.fixture(scope="module")
def fitted(builder, xgb_fixed, small_lstm_cfg):
    cutoff = builder.index_of("2000-12")
    xgb = XGBForecaster("precip_total", 12, {"max_depth": 2, "min_child_weight": 5, "reg_lambda": 1.0}, xgb_fixed, 7)
    xgb.fit(builder, builder.first_valid_issue(), cutoff, H)
    lstm = LSTMForecaster(12, 16, small_lstm_cfg, TARGETS, 18).fit(builder, builder.first_valid_issue(), cutoff)
    return xgb, lstm, cutoff


def test_baseline_output(builder):
    issues = np.arange(builder.first_valid_issue(), builder.first_valid_issue() + 12)
    df = baseline_predictions(builder, issues, H)
    assert len(df) == len(issues) * 18 * 4 * 3
    assert set(df.model) == {"clim_all", "clim_30", "trend_30"}
    assert (df[df.variable == "precip_total"].pred >= 0).all()


def test_xgb_prediction_dimensions_and_limits(builder, fitted):
    xgb, _, cutoff = fitted
    issues = np.arange(cutoff, cutoff + 6)
    p = xgb.predict(builder, issues, H)
    assert len(p) == 6 * 18 and set(p.horizon) == set(H)
    assert (p.pred >= 0).all()
    assert p.pred.notna().all()


def test_xgb_save_load_roundtrip(builder, fitted, tmp_path):
    xgb, _, cutoff = fitted
    path = tmp_path / "x.joblib"
    xgb.save(path)
    loaded = XGBForecaster.load(path)
    issues = np.arange(cutoff, cutoff + 3)
    pd.testing.assert_frame_equal(xgb.predict(builder, issues, H), loaded.predict(builder, issues, H))


def test_xgb_reproducible(builder, xgb_fixed):
    cutoff = builder.index_of("1995-12")
    args = ("temp_mean", 12, {"max_depth": 2, "min_child_weight": 5, "reg_lambda": 1.0}, xgb_fixed, 3)
    a = XGBForecaster(*args).fit(builder, builder.first_valid_issue(), cutoff, H)
    b = XGBForecaster(*args).fit(builder, builder.first_valid_issue(), cutoff, H)
    issues = np.arange(cutoff, cutoff + 2)
    np.testing.assert_array_equal(a.predict(builder, issues, H).pred, b.predict(builder, issues, H).pred)


def test_lstm_dimensions_roundtrip_and_reproducibility(builder, fitted, small_lstm_cfg, tmp_path):
    _, lstm, cutoff = fitted
    issues = np.arange(cutoff, cutoff + 4)
    z, _ = lstm.predict_z(builder, issues)
    assert z.shape == (4, 18, 4)
    p = lstm.predict(builder, issues, H)
    assert len(p) == 4 * 18 * 4
    path = tmp_path / "l.pt"
    lstm.save(path)
    pd.testing.assert_frame_equal(p, LSTMForecaster.load(path).predict(builder, issues, H))
    again = LSTMForecaster(12, 16, small_lstm_cfg, TARGETS, 18).fit(builder, builder.first_valid_issue(), cutoff)
    np.testing.assert_allclose(again.predict(builder, issues, H).pred, p.pred, rtol=1e-5)


def test_lstm_masks_unobserved_targets(builder, small_lstm_cfg):
    lstm = LSTMForecaster(12, 8, small_lstm_cfg, TARGETS, 18)
    cutoff = builder.index_of("1990-12")
    issues = np.arange(cutoff - 5, cutoff)
    arr = lstm._arrays(builder, issues, cutoff=cutoff)
    tgt = issues[:, None] + np.arange(1, 19)[None, :]
    assert not arr["mask"][tgt > cutoff].any()


def test_physical_limits():
    assert (enforce_limits("precip_total", np.array([-3.0, 5.0])) == [0.0, 5.0]).all()
    out = enforce_limits("sunshine_total", np.array([-1.0, 100.0, 900.0]), np.array([300.0, 300.0, 300.0]))
    assert list(out) == [0.0, 100.0, 300.0]
    assert enforce_limits("temp_mean", np.array([-25.0]))[0] == -25.0


def test_sunshine_predictions_within_daylight(builder, fitted):
    _, lstm, cutoff = fitted
    issues = np.arange(cutoff, cutoff + 3)
    p = lstm.predict(builder, issues, H)
    s = p[p.variable == "sunshine_total"]
    assert (s.pred <= builder.max_daylight(s.target_index.to_numpy()) + 1e-9).all()


def test_interval_calibration_coverage_and_roundtrip():
    rng = np.random.default_rng(0)
    n = 4000
    df = pd.DataFrame({"model": "m", "variable": "v", "horizon": rng.integers(1, 19, n),
                       "pred": 0.0, "std30": 2.0, "obs": rng.normal(0, 2.0, n)})
    cal = ResidualIntervalCalibrator(0.8, 1, 60).fit(df)
    q = cal.table[("m", "v", 5)]
    assert q["q_lo"] == pytest.approx(-1.2816, abs=0.15) and q["q_hi"] == pytest.approx(1.2816, abs=0.15)
    new = pd.DataFrame({"model": "m", "variable": "v", "horizon": rng.integers(1, 19, n), "pred": 0.0,
                        "std30": 2.0, "obs": rng.normal(0, 2.0, n), "target_index": 0})
    out = apply_intervals(new, cal)
    assert coverage(out.obs, out.lo, out.hi) == pytest.approx(0.8, abs=0.03)
    cal2 = ResidualIntervalCalibrator.from_json(cal.to_json())
    assert cal2.table == cal.table


def test_interval_not_fabricated_without_calibration_data():
    cal = ResidualIntervalCalibrator(0.8, 1, 60)
    lo, hi = cal.bounds("m", "v", 3, np.array([1.0]), np.array([1.0]))
    assert np.isnan(lo).all() and np.isnan(hi).all()


def test_metrics():
    obs, pred = np.array([1.0, 2.0, 3.0]), np.array([2.0, 2.0, 5.0])
    assert mae(obs, pred) == pytest.approx(1.0)
    assert rmse(obs, pred) == pytest.approx(np.sqrt(5 / 3))
    assert bias(obs, pred) == pytest.approx(1.0)
    df = pd.DataFrame({"model": ["clim_30"] * 3 + ["x"] * 3, "variable": "v", "horizon": 1,
                       "obs": list(obs) * 2, "pred": [2.0, 2.0, 5.0, 1.0, 2.0, 4.0]})
    s = summarize(df, ["variable", "model", "horizon"]).set_index("model")
    assert s.loc["clim_30", "MAE_skill"] == pytest.approx(0.0)
    assert s.loc["x", "MAE_skill"] == pytest.approx(1 - (1 / 3) / 1.0)


def test_block_bootstrap_detects_clear_improvement():
    rng = np.random.default_rng(1)
    n = 600
    obs = rng.normal(0, 1, n)
    years = np.repeat(np.arange(50), 12)
    base = pd.DataFrame({"issue_index": np.arange(n), "target_index": np.arange(n), "variable": "v",
                         "obs": obs, "target_year": years})
    df = pd.concat([base.assign(model="clim_30", pred=0.0), base.assign(model="good", pred=obs * 0.8)])
    r = block_bootstrap_skill(df, "good")
    assert r["skill"] > 0.5 and r["ci_low"] > 0 and r["p_not_better"] == 0
