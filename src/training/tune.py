"""Development-period model selection (hyperparameters and input window).

Protocol
--------
* Models are trained on targets up to ``development_train_end`` (1999-12).
* They then issue forecasts every month from 1999-12 to 2009-11 using only the observations
  available at each issue month; forecasts are verified against targets in 2000-01..2009-12.
* Selection criterion: mean absolute error over all horizons 1..18 (XGBoost: per target;
  LSTM: mean MAE skill score vs. Clim-30 over the four targets, since it is multi-output).
* The test period (targets from 2010-01) is never used for any choice.
* The validation forecasts of the selected configurations are kept: they are genuine
  out-of-sample errors and seed the interval calibration of the later backtest.
"""
from __future__ import annotations

import json
import logging
import time

import numpy as np
import pandas as pd

from src.evaluation.metrics import mae
from src.models.baselines import baseline_predictions
from src.models.lstm_model import LSTMForecaster
from src.models.xgb_model import XGBForecaster
from src.training.common import add_period_columns, make_context, selected_config_path, seed_everything, xgb_grid

log = logging.getLogger(__name__)


def _val_filter(df: pd.DataFrame, lo: int, hi: int) -> pd.DataFrame:
    return df[(df["target_index"] >= lo) & (df["target_index"] <= hi)]


def run_tuning(location_key: str, include_lstm: bool = True) -> dict:
    ctx = make_context(location_key)
    cfg, fb = ctx.cfg, ctx.fb
    seed_everything(cfg["seed"])
    sp = cfg["splits"]
    cutoff = ctx.idx(sp["development_train_end"])
    v_lo, v_hi = ctx.idx(sp["validation_start"]), ctx.idx(sp["validation_end"])
    val_issues = np.arange(cutoff, v_hi)
    H = ctx.horizons
    log.info("Development: first issue %s, train cutoff %s, validation targets %s..%s",
             fb.period(ctx.first_issue), fb.period(cutoff), fb.period(v_lo), fb.period(v_hi))

    base = _val_filter(baseline_predictions(fb, val_issues, H), v_lo, v_hi)
    clim_mae = base[base.model == "clim_30"].groupby("variable").apply(lambda g: mae(g.obs, g.pred)).to_dict()

    # ---------------------------------------------------------------- XGBoost
    xgb_rows, best_xgb, xgb_val_preds = [], {}, {}
    for var in cfg["targets"]:
        for window in cfg["xgboost"]["windows"]:
            for params in xgb_grid(cfg):
                t0 = time.time()
                model = XGBForecaster(var, window, params, cfg["xgboost"]["fixed"], cfg["seed"])
                model.fit(fb, ctx.first_issue, cutoff, H)
                pred = _val_filter(model.predict(fb, val_issues, H), v_lo, v_hi)
                score = mae(pred.obs, pred.pred)
                row = {"variable": var, "window": window, **params, "n_trees": model.best_iteration,
                       "val_MAE": score, "val_MAE_clim30": clim_mae[var], "val_MAE_skill": 1 - score / clim_mae[var],
                       "seconds": round(time.time() - t0, 1)}
                xgb_rows.append(row)
                if var not in best_xgb or score < best_xgb[var]["val_MAE"]:
                    best_xgb[var] = {"window": window, "params": params, "val_MAE": score,
                                     "n_trees": model.best_iteration}
                    xgb_val_preds[var] = pred
            log.info("XGB %s window=%d done; best so far %s", var, window, best_xgb[var])
    xgb_table = pd.DataFrame(xgb_rows)
    xgb_table.to_csv(ctx.dirs["results"] / "tuning_xgboost.csv", index=False, float_format="%.5g")

    preds = [base] + list(xgb_val_preds.values())
    selected = {"xgboost": best_xgb, "development_train_end": sp["development_train_end"],
                "first_issue": str(fb.period(ctx.first_issue))}

    # ------------------------------------------------------------------- LSTM
    if include_lstm:
        lstm_rows, best = [], None
        for window in cfg["lstm"]["windows"]:
            for hidden in cfg["lstm"]["hidden_sizes"]:
                t0 = time.time()
                model = LSTMForecaster(window, hidden, cfg["lstm"], cfg["targets"], cfg["horizons"]["max"])
                model.fit(fb, ctx.first_issue, cutoff)
                pred = _val_filter(model.predict(fb, val_issues, H), v_lo, v_hi)
                per_var = pred.groupby("variable").apply(lambda g: mae(g.obs, g.pred)).to_dict()
                skills = {v: 1 - per_var[v] / clim_mae[v] for v in cfg["targets"]}
                mean_skill = float(np.mean(list(skills.values())))
                row = {"window": window, "hidden": hidden, "best_epochs": str(model.best_epochs),
                       **{f"val_MAE_{v}": per_var[v] for v in cfg["targets"]},
                       **{f"val_skill_{v}": skills[v] for v in cfg["targets"]},
                       "mean_skill": mean_skill, "seconds": round(time.time() - t0, 1)}
                lstm_rows.append(row)
                log.info("LSTM window=%d hidden=%d mean skill %.4f (%.0fs)", window, hidden, mean_skill,
                         row["seconds"])
                if best is None or mean_skill > best["mean_skill"]:
                    best = {"window": window, "hidden": hidden, "mean_skill": mean_skill,
                            "best_epochs": model.best_epochs}
                    lstm_pred = pred
        pd.DataFrame(lstm_rows).to_csv(ctx.dirs["results"] / "tuning_lstm.csv", index=False, float_format="%.5g")
        selected["lstm"] = best
        preds.append(lstm_pred)

    val_preds = add_period_columns(pd.concat(preds, ignore_index=True), fb)
    val_preds.to_csv(ctx.dirs["results"] / "validation_predictions.csv", index=False, float_format="%.6g")
    selected_config_path(ctx).write_text(json.dumps(selected, indent=2), "utf-8")
    log.info("Selected configuration: %s", json.dumps(selected))
    return selected
