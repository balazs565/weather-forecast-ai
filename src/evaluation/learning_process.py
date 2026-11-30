"""How the models learned: learning curves and training snapshots.

The experiment re-runs model training on the development split (training targets up to
1999-12, validation targets 2000-01..2009-12) and records the model's state *during* training:

* LSTM: after every epoch (epoch 0 = untrained, randomly initialised network) the training loss,
  the inner-validation loss used for early stopping, the loss on the 2000-2009 validation
  forecasts, the MAE skill vs. the 30-year climatology per variable, and snapshots of the actual
  forecasts at selected epochs. Training deliberately continues past the early-stopping point,
  so the over-fitting phase is visible.
* XGBoost: after every boosting round (tree) the same error measures, and the skill at
  selected numbers of trees (0 trees = constant starting value).

Two configurations are compared:

* ``initial``: the first configuration used when the project was built (LSTM learning rate 1e-3,
  weight decay 1e-4; XGBoost depth 3, min_child_weight 5, learning rate 0.03). In that run the
  early stopping halted after 1 epoch / 3 trees, which revealed how weak the signal is.
* ``final``: the configuration selected by the development-period tuning and used for all
  reported results (stronger regularisation, lower learning rate, longer inner validation).
* ``final_2009``: the final configuration trained ten years later (targets up to 2009-12) and
  checked on 2010-2019, to show what is learned once the 2000s warming is in the training data.
  This run is illustrative only; no modelling choice depends on it.

Everything is reproducible (fixed seeds, deterministic algorithms) and uses only real data.
"""
from __future__ import annotations

import json
import logging
import time

import numpy as np
import pandas as pd
import torch
from torch import nn
from xgboost import XGBRegressor

from src.features.build import FeatureBuilder
from src.models.lstm_model import LSTMForecaster, _set_seed, masked_mse
from src.models.xgb_model import training_rows
from src.training.common import load_selected_config, make_context

log = logging.getLogger(__name__)

INITIAL_CONFIG = {
    "lstm": {"window": 36, "hidden": 64,
             "overrides": {"learning_rate": 1e-3, "weight_decay": 1e-4, "patience": 25,
                           "inner_validation_fraction": 0.15}},
    "xgboost": {"window": 24, "params": {"max_depth": 3, "min_child_weight": 5, "reg_lambda": 1.0},
                "overrides": {"learning_rate": 0.03, "colsample_bytree": 0.6, "inner_validation_fraction": 0.15}},
}
LSTM_EPOCHS = 120
SNAPSHOT_EPOCHS = [0, 1, 2, 3, 5, 8, 10, 15, 20, 30, 45, 60, 90, 120]
SNAPSHOT_HORIZONS = [1, 12]
XGB_TREES = 800
XGB_CHECKPOINTS = [0, 1, 2, 3, 5, 10, 20, 50, 100, 200, 400, 800]


def early_stopping_point(curve: list[float], patience: int, min_delta: float = 0.0,
                         start: int = 1) -> tuple[int, int]:
    """Replay early stopping on a recorded validation curve (index 0 = before training).

    Mirrors the real training code: the first candidate is step ``start`` (1 = after the first
    epoch / tree; the untouched initial state is never selected), an improvement must exceed
    ``min_delta`` (LSTM code: 1e-5; XGBoost: 0), and training halts after ``patience`` steps
    without improvement. Returns (best_step, stop_step); stop_step = len(curve)-1 if it never triggers.
    """
    best, best_step, bad = curve[start], start, 0
    for step in range(start + 1, len(curve)):
        if curve[step] < best - min_delta:
            best, best_step, bad = curve[step], step, 0
        else:
            bad += 1
            if bad >= patience:
                return best_step, step
    return best_step, len(curve) - 1


# ----------------------------------------------------------------------------- LSTM
def _lstm_run(ctx, label: str, window: int, hidden: int, lstm_cfg: dict, seed: int, cutoff: int,
              val_issues: np.ndarray, v_lo: int, v_hi: int) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    fb: FeatureBuilder = ctx.fb
    targets, H = ctx.cfg["targets"], ctx.cfg["horizons"]["max"]
    torch.set_num_threads(lstm_cfg.get("num_threads", 4))
    torch.use_deterministic_algorithms(True)
    model = LSTMForecaster(window, hidden, lstm_cfg, targets, H)
    first = ctx.first_issue
    issues = np.arange(first, cutoff)
    split = first + int((1 - lstm_cfg["inner_validation_fraction"]) * (cutoff - first))
    tr_issues, va_issues = issues[issues < split], issues[issues >= split]
    a_tr = model._arrays(fb, tr_issues, cutoff=split)
    a_va = model._arrays(fb, va_issues, cutoff=cutoff)
    model._fit_scaler(a_tr["X"], a_tr["static"])

    def tensors(a, mask=None):
        X, S = model._scale(a["X"], a["static"])
        m = a["mask"] if mask is None else mask
        return X, S, torch.tensor(a["Y"]), torch.tensor(m, dtype=torch.float32)

    tr, va = tensors(a_tr), tensors(a_va)
    a_ext = fb.lstm_arrays(val_issues, window)
    tgt = val_issues[:, None] + np.arange(1, H + 1)[None, :]
    ext_mask = a_ext["mask"] & ((tgt >= v_lo) & (tgt <= v_hi))[:, :, None]
    ext = tensors(a_ext, ext_mask)
    obs = a_ext["clim30"] + a_ext["Y"] * a_ext["std30"]
    clim_mae = {v: float(np.abs(obs[..., k] - a_ext["clim30"][..., k])[ext_mask[..., k]].mean())
                for k, v in enumerate(targets)}

    curves, preds = [], {}

    def evaluate(net, phase: str, epoch: int, train_t, inner_t, ext_t) -> None:
        net.eval()
        with torch.no_grad():
            row = {"config": label, "phase": phase, "epoch": epoch,
                   "train_loss": float(masked_mse(net(train_t[0], train_t[1]), train_t[2], train_t[3])),
                   "inner_val_loss": (float(masked_mse(net(inner_t[0], inner_t[1]), inner_t[2], inner_t[3]))
                                      if inner_t is not None else np.nan),
                   "val_loss": float(masked_mse(net(ext_t[0], ext_t[1]), ext_t[2], ext_t[3]))}
            z = net(ext_t[0], ext_t[1]).numpy()
        pred = a_ext["clim30"] + z * a_ext["std30"]
        skills = []
        for k, v in enumerate(targets):
            m = ext_mask[..., k]
            mae = float(np.abs(pred[..., k] - obs[..., k])[m].mean())
            row[f"val_MAE_{v}"] = mae
            row[f"val_skill_{v}"] = 1 - mae / clim_mae[v]
            skills.append(row[f"val_skill_{v}"])
        row["val_mean_skill"] = float(np.mean(skills))
        row["val_mean_offset_temp"] = float((pred[..., 0] - a_ext["clim30"][..., 0])[ext_mask[..., 0]].mean())
        curves.append(row)
        preds[(phase, epoch)] = pred[:, [h - 1 for h in SNAPSHOT_HORIZONS], :].copy()

    def train(phase: str, train_t, inner_t, ext_t, epochs: int) -> None:
        # Identical to LSTMForecaster._train_one: same seeding, optimiser, batches and clipping.
        _set_seed(seed)
        net = model._new_net(train_t[0].shape[-1], train_t[1].shape[-1])
        opt = torch.optim.Adam(net.parameters(), lr=lstm_cfg["learning_rate"], weight_decay=lstm_cfg["weight_decay"])
        gen = torch.Generator().manual_seed(seed)
        evaluate(net, phase, 0, train_t, inner_t, ext_t)
        n = len(train_t[0])
        for epoch in range(1, epochs + 1):
            net.train()
            perm = torch.randperm(n, generator=gen)
            for b in range(0, n, lstm_cfg["batch_size"]):
                idx = perm[b:b + lstm_cfg["batch_size"]]
                opt.zero_grad()
                loss = masked_mse(net(train_t[0][idx], train_t[1][idx]), train_t[2][idx], train_t[3][idx])
                loss.backward()
                nn.utils.clip_grad_norm_(net.parameters(), lstm_cfg["grad_clip"])
                opt.step()
            evaluate(net, phase, epoch, train_t, inner_t, ext_t)

    # Phase 1: train on the older part, watch the inner validation (recent years) -> stopping epoch.
    # Training continues past that point (to LSTM_EPOCHS) only to make over-fitting visible.
    train("early_stopping", tr, va, ext, LSTM_EPOCHS)
    p1 = pd.DataFrame([r for r in curves if r["phase"] == "early_stopping"])
    best, stop = early_stopping_point(p1["inner_val_loss"].tolist(), lstm_cfg["patience"], min_delta=1e-5)
    # Phase 2: as in production, retrain on ALL data up to the cutoff (incl. the recent years held out
    # in phase 1) for the chosen number of epochs; the scaler is refitted on all data, as in the real code.
    a_all = model._arrays(fb, issues, cutoff=cutoff)
    model._fit_scaler(a_all["X"], a_all["static"])
    train("refit", tensors(a_all), None, tensors(a_ext, ext_mask), best)

    curve = pd.DataFrame(curves)
    p2 = curve[curve.phase == "refit"]
    snaps = []
    keys = [("early_stopping", e) for e in sorted(set(SNAPSHOT_EPOCHS) | {best, stop})] + [("refit", best)]
    for phase, epoch in keys:
        pred = preds[(phase, epoch)]
        for k, v in enumerate(targets):
            for j, h in enumerate(SNAPSHOT_HORIZONS):
                m = ext_mask[:, h - 1, k]
                snaps.append(pd.DataFrame({
                    "config": label, "phase": phase, "epoch": epoch, "variable": v, "horizon": h,
                    "target_month": [str(fb.period(i)) for i in (val_issues + h)[m]],
                    "pred": pred[m, j, k], "obs": obs[m, h - 1, k], "clim_30": a_ext["clim30"][m, h - 1, k]}))
    bp1 = p1.iloc[best]
    summary = {"window": window, "hidden": hidden, "learning_rate": lstm_cfg["learning_rate"],
               "weight_decay": lstm_cfg["weight_decay"], "patience": lstm_cfg["patience"],
               "inner_validation_fraction": lstm_cfg["inner_validation_fraction"], "seed": seed,
               "inner_split_month": str(fb.period(split)),
               "early_stopping_best_epoch": best, "early_stopping_halt_epoch": stop,
               "skill_epoch0": {v: float(p1.iloc[0][f"val_skill_{v}"]) for v in targets},
               "skill_at_best": {v: float(bp1[f"val_skill_{v}"]) for v in targets},
               "skill_last_epoch": {v: float(p1.iloc[-1][f"val_skill_{v}"]) for v in targets},
               "skill_after_refit": {v: float(p2.iloc[-1][f"val_skill_{v}"]) for v in targets},
               "temp_offset_at_best": float(bp1["val_mean_offset_temp"]),
               "temp_offset_after_refit": float(p2.iloc[-1]["val_mean_offset_temp"]),
               "best_external_val_epoch": int(p1["val_loss"].idxmin()),
               "val_loss_climatology": float((a_ext["Y"] ** 2)[ext_mask].mean()),  # z = 0 forecast
               "train_loss_epoch0": float(p1.iloc[0]["train_loss"]),
               "train_loss_last": float(p1.iloc[-1]["train_loss"])}
    return curve, pd.concat(snaps, ignore_index=True), summary


# -------------------------------------------------------------------------- XGBoost
def _base_score(model: XGBRegressor) -> float:
    cfg = json.loads(model.get_booster().save_config())
    return float(str(cfg["learner"]["learner_model_param"]["base_score"]).strip("[]"))


def _xgb_run(ctx, label: str, var: str, window: int, params: dict, fixed: dict, cutoff: int,
             val_issues: np.ndarray, v_lo: int, v_hi: int) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    fb: FeatureBuilder = ctx.fb
    H = ctx.horizons
    first = ctx.first_issue
    X, meta = training_rows(fb, var, window, first, cutoff, H)
    split = first + int((1 - fixed["inner_validation_fraction"]) * (cutoff - first))
    tr = (meta["target_index"] <= split).to_numpy()
    iv = (meta["issue_index"] > split).to_numpy()
    Xv, mv = fb.xgb_design(var, val_issues, window, H)
    keep = ((mv["target_index"] >= v_lo) & (mv["target_index"] <= v_hi) & mv["z"].notna()).to_numpy()
    Xv, mv = Xv[keep], mv[keep].reset_index(drop=True)
    def make(n):
        return XGBRegressor(n_estimators=n, learning_rate=fixed["learning_rate"], subsample=fixed["subsample"],
                            colsample_bytree=fixed["colsample_bytree"], tree_method=fixed["tree_method"],
                            n_jobs=fixed["n_jobs"], random_state=ctx.cfg["seed"], objective="reg:squarederror",
                            eval_metric="rmse", **params)

    clim_mae = float(np.abs(mv["obs"] - mv["clim_30"]).mean())

    def skill_rows(model, base, phase, trees_list, best=None):
        rows = []
        for k in trees_list:
            z = np.full(len(Xv), base) if k == 0 else model.predict(Xv, iteration_range=(0, k))
            pred = mv["clim_30"].to_numpy() + z * mv["std30"].to_numpy()
            mae = float(np.abs(pred - mv["obs"].to_numpy()).mean())
            rows.append({"config": label, "variable": var, "phase": phase, "trees": k, "val_MAE": mae,
                         "val_skill": 1 - mae / clim_mae, "is_early_stopping_choice": k == best,
                         "val_mean_offset": float((pred - mv["clim_30"].to_numpy()).mean())})
        return rows

    # Phase 1: trees on the older part, watch the inner validation (recent years) -> stopping point.
    model = make(XGB_TREES)
    model.fit(X[tr], meta["z"][tr], eval_set=[(X[tr], meta["z"][tr]), (X[iv], meta["z"][iv]), (Xv, mv["z"])],
              verbose=False)
    res = model.evals_result()
    base = _base_score(model)

    def rmse0(z, b0):
        return float(np.sqrt(np.mean((np.asarray(z) - b0) ** 2)))

    curve = pd.DataFrame({
        "config": label, "variable": var, "phase": "early_stopping", "trees": np.arange(0, XGB_TREES + 1),
        "train_rmse": [rmse0(meta["z"][tr], base)] + res["validation_0"]["rmse"],
        "inner_val_rmse": [rmse0(meta["z"][iv], base)] + res["validation_1"]["rmse"],
        "val_rmse": [rmse0(mv["z"], base)] + res["validation_2"]["rmse"],
    })
    best, stop = early_stopping_point(curve["inner_val_rmse"].tolist(), fixed["early_stopping_rounds"])
    checks = skill_rows(model, base, "early_stopping", sorted(set(XGB_CHECKPOINTS + [best])), best)

    # Phase 2: as in production, refit on ALL rows up to the cutoff with the chosen number of trees.
    refit = make(best)
    refit.fit(X, meta["z"], eval_set=[(X, meta["z"]), (Xv, mv["z"])], verbose=False)
    r2 = refit.evals_result()
    base2 = _base_score(refit)
    curve = pd.concat([curve, pd.DataFrame({
        "config": label, "variable": var, "phase": "refit", "trees": np.arange(0, best + 1),
        "train_rmse": [rmse0(meta["z"], base2)] + r2["validation_0"]["rmse"], "inner_val_rmse": np.nan,
        "val_rmse": [rmse0(mv["z"], base2)] + r2["validation_1"]["rmse"]})], ignore_index=True)
    checks += skill_rows(refit, base2, "refit", sorted({0, best} | {k for k in XGB_CHECKPOINTS if k < best}), best)
    checks = pd.DataFrame(checks)
    p1, p2 = checks[checks.phase == "early_stopping"], checks[checks.phase == "refit"]
    summary = {"window": window, **params, "learning_rate": fixed["learning_rate"],
               "inner_validation_fraction": fixed["inner_validation_fraction"], "base_score": base,
               "early_stopping_best_trees": best, "early_stopping_halt_trees": stop,
               "skill_at_best": float(p1[p1.trees == best].val_skill.iloc[0]),
               "skill_at_max_trees": float(p1[p1.trees == XGB_TREES].val_skill.iloc[0]),
               "skill_after_refit": float(p2[p2.trees == best].val_skill.iloc[0]),
               "offset_at_best": float(p1[p1.trees == best].val_mean_offset.iloc[0]),
               "offset_after_refit": float(p2[p2.trees == best].val_mean_offset.iloc[0]),
               "best_external_val_trees": int(curve[curve.phase == "early_stopping"]["val_rmse"].idxmin()),
               "val_rmse_climatology": float(np.sqrt(np.mean(mv["z"] ** 2)))}  # z = 0 forecast
    return curve, checks, summary


# --------------------------------------------------------------------------- runner
def run_learning_process(location_key: str) -> dict:
    t0 = time.time()
    ctx = make_context(location_key)
    cfg, fb = ctx.cfg, ctx.fb
    selected = load_selected_config(ctx)
    sp = cfg["splits"]
    cutoff = ctx.idx(sp["development_train_end"])
    v_lo, v_hi = ctx.idx(sp["validation_start"]), ctx.idx(sp["validation_end"])
    seed = cfg["lstm"]["ensemble_seeds"][0]

    initial = {"lstm": (INITIAL_CONFIG["lstm"]["window"], INITIAL_CONFIG["lstm"]["hidden"],
                        {**cfg["lstm"], **INITIAL_CONFIG["lstm"]["overrides"]}),
               "xgboost": {v: (INITIAL_CONFIG["xgboost"]["window"], INITIAL_CONFIG["xgboost"]["params"],
                               {**cfg["xgboost"]["fixed"], **INITIAL_CONFIG["xgboost"]["overrides"]})
                           for v in cfg["targets"]}}
    final = {"lstm": (selected["lstm"]["window"], selected["lstm"]["hidden"], cfg["lstm"]),
             "xgboost": {v: (s["window"], s["params"], cfg["xgboost"]["fixed"])
                         for v, s in selected["xgboost"].items()}}
    # "final_2009": the same final configuration trained ten years later (targets up to 2009-12) and
    # checked on 2010-2019. Illustrative only - no modelling choice is based on it. It shows what the
    # models learn once the accelerated warming of the 2000s is part of the training data.
    late_cut = ctx.idx("2009-12")
    experiments = {
        "initial": {**initial, "cutoff": cutoff, "v_lo": v_lo, "v_hi": v_hi},
        "final": {**final, "cutoff": cutoff, "v_lo": v_lo, "v_hi": v_hi},
        "final_2009": {**final, "cutoff": late_cut, "v_lo": ctx.idx("2010-01"), "v_hi": ctx.idx("2019-12")},
    }
    lstm_curves, lstm_snaps, xgb_curves, xgb_checks = [], [], [], []
    summary = {"location": location_key, "lstm": {}, "xgboost": {}}
    for label, c in experiments.items():
        window, hidden, lcfg = c["lstm"]
        issues_v = np.arange(c["cutoff"], c["v_hi"])
        curve, snaps, s = _lstm_run(ctx, label, window, hidden, lcfg, seed, c["cutoff"], issues_v, c["v_lo"], c["v_hi"])
        lstm_curves.append(curve)
        lstm_snaps.append(snaps)
        summary["lstm"][label] = s
        log.info("LSTM %s: early stopping keeps epoch %d (halts at %d)", label, s["early_stopping_best_epoch"],
                 s["early_stopping_halt_epoch"])
        summary["xgboost"][label] = {}
        for var, (window, params, fixed) in c["xgboost"].items():
            curve, checks, s = _xgb_run(ctx, label, var, window, params, fixed, c["cutoff"], issues_v,
                                        c["v_lo"], c["v_hi"])
            xgb_curves.append(curve)
            xgb_checks.append(checks)
            summary["xgboost"][label][var] = s
            log.info("XGB %s %s: early stopping keeps %d trees", label, var, s["early_stopping_best_trees"])

    summary["experiments"] = {k: {"train_targets_until": str(fb.period(v["cutoff"])),
                                  "validation": [str(fb.period(v["v_lo"])), str(fb.period(v["v_hi"]))]}
                              for k, v in experiments.items()}
    res = ctx.dirs["results"]
    pd.concat(lstm_curves).to_csv(res / "learning_lstm_curves.csv", index=False, float_format="%.6g")
    pd.concat(lstm_snaps).to_csv(res / "learning_lstm_snapshots.csv", index=False, float_format="%.5g")
    pd.concat(xgb_curves).to_csv(res / "learning_xgb_curves.csv", index=False, float_format="%.6g")
    pd.concat(xgb_checks).to_csv(res / "learning_xgb_checkpoints.csv", index=False, float_format="%.6g")
    (res / "learning_summary.json").write_text(json.dumps(summary, indent=2), "utf-8")
    log.info("Learning-process experiment finished in %.0fs", time.time() - t0)
    return summary
