"""What the models forecast BEFORE training, and how good that would have been.

"Untrained" means the exact state the training starts from:

* LSTM: the production architecture with the initial (random) weights produced by the same seeds
  the training uses, and the same input scaling. Its output is a small, essentially arbitrary
  anomaly, so the forecast stays close to (but not exactly at) the 30-year climatology.
* XGBoost: zero trees, i.e. the constant starting value of boosting (``base_score`` = the mean
  standardized anomaly of the training rows), added to the 30-year climatology.

Outputs per location (``reports/results/<loc>/``):

* ``untrained_forecast.csv``: forecasts from the latest data (the dashboard's issue month) for
  horizons 1-18, untrained and trained models side by side.
* ``untrained_metrics_by_horizon.csv``, ``untrained_metrics_overall.csv`` and
  ``untrained_skill_bootstrap.csv``: the rolling-origin backtest (same origins and issue months as
  the real backtest, targets 2010 onward) repeated with the untrained models, next to the trained
  models' errors on exactly the same forecasts.
"""
from __future__ import annotations

import copy
import logging
import time

import numpy as np
import pandas as pd

from src.evaluation.learning_process import _base_score
from src.evaluation.metrics import block_bootstrap_skill, summarize
from src.features.build import FeatureBuilder
from src.models.constraints import enforce_limits
from src.models.lstm_model import LSTMForecaster, _set_seed
from src.models.xgb_model import XGBForecaster, training_rows
from src.training.common import add_period_columns, load_selected_config, make_context

log = logging.getLogger(__name__)

UNTRAINED = {"lstm": "lstm_untrained", "xgboost": "xgboost_untrained"}
COLS = ["issue_index", "target_index", "horizon", "variable", "model", "pred", "obs", "std30", "clim_30"]


# ---------------------------------------------------------------------------- models
def untrained_lstm_like(trained: LSTMForecaster) -> LSTMForecaster:
    """Copy of a fitted LSTM whose networks are reset to their seeded initial weights.

    The scaler and input channels are kept, so the copy sees exactly the inputs the trained
    model sees. ``LSTMForecaster._train_one`` creates each network right after ``_set_seed(seed)``,
    so these are the weights before the first gradient step (in both training phases).
    """
    m = copy.copy(trained)
    m.nets, m.best_epochs = [], [0] * len(trained.cfg["ensemble_seeds"])
    for seed in trained.cfg["ensemble_seeds"]:
        _set_seed(seed)
        net = trained._new_net(len(trained.channel_names), len(trained.scaler["s_mean"]))
        net.eval()
        m.nets.append(net)
    return m


def untrained_lstm_at(ctx, selected: dict, cutoff: int) -> LSTMForecaster:
    """The untrained state of the LSTM that the backtest trains at ``cutoff`` (same scaling)."""
    s, cfg = selected["lstm"], ctx.cfg
    m = LSTMForecaster(s["window"], s["hidden"], cfg["lstm"], cfg["targets"], cfg["horizons"]["max"])
    issues = np.arange(ctx.first_issue, cutoff)
    if cfg["lstm"].get("refit_full", True):
        a = m._arrays(ctx.fb, issues, cutoff=cutoff)            # production: scaler refitted on all data
    else:
        split = ctx.first_issue + int((1 - cfg["lstm"]["inner_validation_fraction"]) * (cutoff - ctx.first_issue))
        a = m._arrays(ctx.fb, issues[issues < split], cutoff=split)
    m._fit_scaler(a["X"], a["static"])
    m.channel_names, m.trained_cutoff = a["channel_names"], cutoff
    return untrained_lstm_like(m)


class ZeroTreeXGB:
    """XGBoost before the first tree: a constant standardized anomaly (the boosting base score)."""

    def __init__(self, var: str, window: int, base_score: float):
        self.var, self.window, self.base_score = var, window, float(base_score)

    @classmethod
    def from_trained(cls, model: XGBForecaster) -> "ZeroTreeXGB":
        return cls(model.var, model.window, _base_score(model.model))

    @classmethod
    def at_cutoff(cls, ctx, selected: dict, var: str, cutoff: int) -> "ZeroTreeXGB":
        """Base score of the model the backtest refits on all rows up to ``cutoff``."""
        s = selected["xgboost"][var]
        X, meta = training_rows(ctx.fb, var, s["window"], ctx.first_issue, cutoff, ctx.horizons)
        probe = XGBForecaster(var, s["window"], s["params"], ctx.cfg["xgboost"]["fixed"], ctx.cfg["seed"])._make(1, None)
        probe.fit(X, meta["z"], verbose=False)
        return cls(var, s["window"], _base_score(probe))

    def predict(self, fb: FeatureBuilder, issues: np.ndarray, horizons: list[int]) -> pd.DataFrame:
        _, meta = fb.xgb_design(self.var, np.asarray(issues), self.window, horizons)
        pred = meta["clim_30"].to_numpy() + self.base_score * meta["std30"].to_numpy()
        daylight = fb.max_daylight(meta["target_index"].to_numpy()) if self.var == "sunshine_total" else None
        out = meta[["issue_index", "target_index", "horizon", "obs", "std30", "clim_30"]].copy()
        out["variable"] = self.var
        out["model"] = UNTRAINED["xgboost"]
        out["pred"] = enforce_limits(self.var, pred, daylight)
        return out


def _lstm_untrained_predict(model: LSTMForecaster, fb, issues, horizons) -> pd.DataFrame:
    p = model.predict(fb, issues, horizons)
    p["model"] = UNTRAINED["lstm"]
    return p


# ---------------------------------------------------------------------------- runner
def untrained_forecast(location_key: str) -> pd.DataFrame:
    """Forecasts from the latest data: untrained vs. trained production models (horizons 1-18)."""
    from src.forecasting.engine import ForecastEngine
    eng = ForecastEngine.load(location_key)
    fb, issues, H = eng.fb, np.array([eng.issue_index]), list(range(1, eng.max_horizon + 1))
    parts = []
    if ("lstm", None) in eng.models:
        parts.append(_lstm_untrained_predict(untrained_lstm_like(eng.models[("lstm", None)]), fb, issues, H))
    for (name, var), m in eng.models.items():
        if name == "xgboost":
            parts.append(ZeroTreeXGB.from_trained(m).predict(fb, issues, H))
    un = pd.concat(parts, ignore_index=True)
    un["target_month"] = [str(fb.period(i)) for i in un.target_index]
    trained = eng.forecast_all()
    trained = trained[trained.model.isin(["lstm", "xgboost", "clim_30"])]
    cols = ["model", "variable", "horizon", "target_month", "pred", "lo", "hi", "clim_30", "std30"]
    out = pd.concat([trained[cols], un.assign(lo=np.nan, hi=np.nan)[cols]], ignore_index=True)
    out.insert(0, "issue_month", str(eng.issue_month))
    return out.sort_values(["variable", "horizon", "model"]).reset_index(drop=True)


def run_untrained(location_key: str) -> dict[str, pd.DataFrame]:
    t0 = time.time()
    ctx = make_context(location_key)
    cfg, fb = ctx.cfg, ctx.fb
    selected = load_selected_config(ctx)
    res = ctx.dirs["results"]
    last = fb.last_index
    test_lo = ctx.idx(cfg["splits"]["test_start"])
    step = cfg["splits"]["refit_every_months"]

    parts = []
    for c in range(test_lo - 1, last, step):          # identical origins/issues to run_backtest
        issues = np.arange(c, min(c + step, last))
        if "lstm" in selected:
            parts.append(_lstm_untrained_predict(untrained_lstm_at(ctx, selected, c), fb, issues, ctx.horizons))
        for var in cfg["targets"]:
            parts.append(ZeroTreeXGB.at_cutoff(ctx, selected, var, c).predict(fb, issues, ctx.horizons))
    un = pd.concat(parts, ignore_index=True)
    un = add_period_columns(un[un["target_index"] <= last][COLS], fb)

    bt = pd.read_csv(res / "backtest_predictions.csv")
    ref = bt[bt.model.isin(["clim_30", "xgboost", "lstm"])][un.columns]
    keys = ["issue_index", "target_index", "variable"]
    n_common = len(un.drop_duplicates(keys).merge(ref.drop_duplicates(keys)[keys], on=keys))
    if n_common != len(un.drop_duplicates(keys)):
        raise RuntimeError("Untrained backtest does not cover the same forecasts as the real backtest")
    both = pd.concat([ref, un], ignore_index=True)

    by_h = summarize(both, ["variable", "model", "horizon"])
    overall = summarize(both, ["variable", "model"])
    rows = []
    for var in cfg["targets"]:
        sub = both[both.variable == var]
        for model in ("lstm_untrained", "lstm", "xgboost_untrained", "xgboost"):
            if model in set(sub.model):
                rows.append({"variable": var, "model": model,
                             **block_bootstrap_skill(sub, model, "clim_30", seed=cfg["seed"])})
    boot = pd.DataFrame(rows)
    fc = untrained_forecast(location_key)

    by_h.to_csv(res / "untrained_metrics_by_horizon.csv", index=False, float_format="%.5g")
    overall.to_csv(res / "untrained_metrics_overall.csv", index=False, float_format="%.5g")
    boot.to_csv(res / "untrained_skill_bootstrap.csv", index=False, float_format="%.5g")
    fc.to_csv(res / "untrained_forecast.csv", index=False, float_format="%.6g")
    log.info("Untrained-model backtest and forecast for %s finished in %.0fs", location_key, time.time() - t0)
    return {"by_horizon": by_h, "overall": overall, "bootstrap": boot, "forecast": fc}
