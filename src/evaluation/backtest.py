"""Rolling-origin backtest on the untouched test period (targets from 2010-01 onward).

For every refit origin (December of each year, 2009-12 .. 2025-12):

1. Models are re-trained on an expanding window using only targets observed by the origin.
2. Forecasts are issued at the origin and at each of the following 11 months, each using only
   observations available at that issue month ("pretend it is November 2023 and forecast
   August 2024"). Horizons 1..18 months, direct (non-recursive) strategy.
3. Prediction intervals are calibrated from out-of-sample residuals verified on or before
   the origin (development-validation forecasts + earlier backtest forecasts).

All forecasts are stored with their verification so that every metric can be recomputed.
"""
from __future__ import annotations

import logging
import time

import numpy as np
import pandas as pd

from src.evaluation.intervals import ResidualIntervalCalibrator, apply_intervals
from src.evaluation.metrics import block_bootstrap_skill, summarize
from src.models.baselines import baseline_predictions
from src.models.lstm_model import LSTMForecaster
from src.models.xgb_model import XGBForecaster
from src.training.common import add_period_columns, load_selected_config, make_context

log = logging.getLogger(__name__)

PRED_COLS = ["issue_index", "target_index", "horizon", "variable", "model", "pred", "lo", "hi", "obs",
             "std30", "clim_30"]


def fit_models(ctx, selected: dict, cutoff: int, include_lstm: bool) -> dict:
    cfg = ctx.cfg
    models = {}
    for var in cfg["targets"]:
        s = selected["xgboost"][var]
        models[("xgboost", var)] = XGBForecaster(var, s["window"], s["params"], cfg["xgboost"]["fixed"],
                                                 cfg["seed"]).fit(ctx.fb, ctx.first_issue, cutoff, ctx.horizons)
    if include_lstm and "lstm" in selected:
        s = selected["lstm"]
        models[("lstm", None)] = LSTMForecaster(s["window"], s["hidden"], cfg["lstm"], cfg["targets"],
                                                cfg["horizons"]["max"]).fit(ctx.fb, ctx.first_issue, cutoff)
    return models


def predict_all(ctx, models: dict, issues: np.ndarray) -> pd.DataFrame:
    parts = [baseline_predictions(ctx.fb, issues, ctx.horizons)]
    for model in models.values():
        parts.append(model.predict(ctx.fb, issues, ctx.horizons))
    return pd.concat(parts, ignore_index=True)


def run_backtest(location_key: str, include_lstm: bool = True) -> pd.DataFrame:
    ctx = make_context(location_key)
    cfg, fb = ctx.cfg, ctx.fb
    selected = load_selected_config(ctx)
    icfg = cfg["intervals"]
    last = fb.last_index
    test_lo = ctx.idx(cfg["splits"]["test_start"])
    step = cfg["splits"]["refit_every_months"]

    val = pd.read_csv(ctx.dirs["results"] / "validation_predictions.csv")
    if not include_lstm:
        val = val[val.model != "lstm"]
    pool_seed = val[["model", "variable", "horizon", "obs", "pred", "std30", "target_index"]]

    cutoffs = list(range(test_lo - 1, last, step))
    preds, train_log = [], []
    for c in cutoffs:
        t0 = time.time()
        issues = np.arange(c, min(c + step, last))
        models = fit_models(ctx, selected, c, include_lstm)
        p = predict_all(ctx, models, issues)
        p = p[p["target_index"] <= last]  # only verifiable forecasts
        history = pd.concat([pool_seed] + [q[pool_seed.columns] for q in preds], ignore_index=True)
        calib = ResidualIntervalCalibrator(icfg["level"], icfg["horizon_pooling"], icfg["min_calibration_samples"])
        calib.fit(history[history["target_index"] <= c])
        p = apply_intervals(p, calib, fb)
        preds.append(p[PRED_COLS])
        entry = {"origin": str(fb.period(c)), "n_issues": len(issues), "seconds": round(time.time() - t0, 1)}
        for (name, var), m in models.items():
            if name == "xgboost":
                entry[f"xgb_trees_{var}"] = m.best_iteration
            else:
                entry["lstm_best_epochs"] = str(m.best_epochs)
        train_log.append(entry)
        log.info("Origin %s: %d issues, %d verified forecasts (%.0fs)", fb.period(c), len(issues), len(p),
                 entry["seconds"])

    out = add_period_columns(pd.concat(preds, ignore_index=True), fb)
    res = ctx.dirs["results"]
    out.to_csv(res / "backtest_predictions.csv", index=False, float_format="%.6g")
    pd.DataFrame(train_log).to_csv(res / "backtest_training_log.csv", index=False)
    compute_metrics(location_key, out)
    return out


def compute_metrics(location_key: str, bt: pd.DataFrame | None = None) -> dict[str, pd.DataFrame]:
    ctx = make_context(location_key)
    res = ctx.dirs["results"]
    if bt is None:
        bt = pd.read_csv(res / "backtest_predictions.csv")
    by_h = summarize(bt, ["variable", "model", "horizon"])
    overall = summarize(bt, ["variable", "model"])
    eval_h = ctx.cfg["horizons"]["evaluation"]
    by_h.to_csv(res / "metrics_by_horizon.csv", index=False, float_format="%.5g")
    overall.to_csv(res / "metrics_overall.csv", index=False, float_format="%.5g")
    by_h[by_h["horizon"].isin(eval_h)].to_csv(res / "metrics_key_horizons.csv", index=False, float_format="%.5g")

    # Block-bootstrap significance of skill per variable and horizon band, against two references:
    # the 30-year climatology (main baseline) and the 30-year linear trend (strongest simple baseline).
    bands = {"1": [1], "2-3": [2, 3], "4-6": [4, 5, 6], "7-12": list(range(7, 13)), "13-18": list(range(13, 19)),
             "all": list(range(1, 19))}
    rows = []
    for var in ctx.cfg["targets"]:
        for band, hs in bands.items():
            sub = bt[(bt["variable"] == var) & (bt["horizon"].isin(hs))]
            for reference in ("clim_30", "trend_30"):
                for model in sorted(sub["model"].unique()):
                    if model == reference or (reference == "trend_30" and model not in ("xgboost", "lstm")):
                        continue
                    r = block_bootstrap_skill(sub, model, reference, seed=ctx.cfg["seed"])
                    rows.append({"variable": var, "horizon_band": band, "model": model, "reference": reference, **r})
    boot = pd.DataFrame(rows)
    boot.to_csv(res / "skill_bootstrap.csv", index=False, float_format="%.5g")

    # Calendar-month breakdown (season-dependent skill)
    by_m = summarize(bt, ["variable", "model", "target_calendar_month"])
    by_m.to_csv(res / "metrics_by_calendar_month.csv", index=False, float_format="%.5g")
    return {"by_horizon": by_h, "overall": overall, "bootstrap": boot, "by_month": by_m}
