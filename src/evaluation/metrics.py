"""Verification metrics and significance testing."""
from __future__ import annotations

import numpy as np
import pandas as pd


def mae(obs, pred) -> float:
    return float(np.mean(np.abs(np.asarray(pred) - np.asarray(obs))))


def rmse(obs, pred) -> float:
    return float(np.sqrt(np.mean((np.asarray(pred) - np.asarray(obs)) ** 2)))


def bias(obs, pred) -> float:
    """Mean bias error: mean(pred - obs); positive = overestimation."""
    return float(np.mean(np.asarray(pred) - np.asarray(obs)))


def coverage(obs, lo, hi) -> float:
    obs, lo, hi = map(np.asarray, (obs, lo, hi))
    ok = ~np.isnan(lo) & ~np.isnan(hi)
    if not ok.any():
        return float("nan")
    return float(np.mean((obs[ok] >= lo[ok]) & (obs[ok] <= hi[ok])))


def summarize(df: pd.DataFrame, by: list[str], reference: str = "clim_30") -> pd.DataFrame:
    """Metrics per group. df needs columns model, variable, horizon, obs, pred (+ lo, hi)."""
    df = df.dropna(subset=["obs", "pred"])
    rows = []
    for key, g in df.groupby(by):
        key = key if isinstance(key, tuple) else (key,)
        r = dict(zip(by, key))
        r.update({"n": len(g), "MAE": mae(g.obs, g.pred), "RMSE": rmse(g.obs, g.pred), "bias": bias(g.obs, g.pred)})
        if "lo" in g:
            r["coverage"] = coverage(g.obs, g.lo, g.hi)
            r["mean_width"] = float(np.nanmean(g.hi - g.lo)) if g.lo.notna().any() else np.nan
        rows.append(r)
    out = pd.DataFrame(rows)
    group_wo_model = [c for c in by if c != "model"]
    ref = out[out["model"] == reference].set_index(group_wo_model)[["MAE", "RMSE"]] if group_wo_model else None
    if ref is not None and len(ref):
        idx = out.set_index(group_wo_model).index
        out["MAE_skill"] = 1 - out["MAE"].to_numpy() / ref["MAE"].reindex(idx).to_numpy()
        out["MSE_skill"] = 1 - out["RMSE"].to_numpy() ** 2 / ref["RMSE"].reindex(idx).to_numpy() ** 2
    return out


def block_bootstrap_skill(df: pd.DataFrame, model: str, reference: str = "clim_30", n_boot: int = 2000,
                          block_col: str = "target_year", seed: int = 0) -> dict:
    """Paired block bootstrap (blocks = target years) of the MAE skill score vs. the reference.

    Forecasts for the same target year share weather noise, so resampling whole years keeps
    their dependence (moving-block idea of Künsch, 1989). Returns the point estimate, a 95%
    percentile interval and the share of bootstrap samples in which the model is NOT better.
    """
    a = df[df["model"] == model].set_index(["issue_index", "target_index", "variable"])
    b = df[df["model"] == reference].set_index(["issue_index", "target_index", "variable"])
    joined = a[["obs", "pred", block_col]].join(b[["pred"]].rename(columns={"pred": "pred_ref"}), how="inner").dropna()
    if joined.empty:
        return {"skill": np.nan, "ci_low": np.nan, "ci_high": np.nan, "p_not_better": np.nan, "n": 0}
    err_m = np.abs(joined["pred"] - joined["obs"])
    err_r = np.abs(joined["pred_ref"] - joined["obs"])
    years = joined[block_col].to_numpy()
    uniq = np.unique(years)
    sums_m = pd.Series(err_m.to_numpy()).groupby(years).sum().reindex(uniq).to_numpy()
    sums_r = pd.Series(err_r.to_numpy()).groupby(years).sum().reindex(uniq).to_numpy()
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, len(uniq), size=(n_boot, len(uniq)))
    skills = 1 - sums_m[draws].sum(1) / sums_r[draws].sum(1)
    point = 1 - err_m.sum() / err_r.sum()
    return {"skill": float(point), "ci_low": float(np.quantile(skills, 0.025)),
            "ci_high": float(np.quantile(skills, 0.975)), "p_not_better": float(np.mean(skills <= 0)),
            "n": int(len(joined)), "n_years": int(len(uniq))}
