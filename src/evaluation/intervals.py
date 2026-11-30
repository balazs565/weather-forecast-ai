"""Empirically calibrated prediction intervals from out-of-sample residuals.

Method (split-conformal style, scale-normalized):

1. Collect out-of-sample forecasts that were verified *before* the issue date
   (development-validation forecasts plus earlier rolling-origin test forecasts).
2. Normalize residuals by the 30-year climatological SD of the target calendar month:
   e = (obs - pred) / sd30. This removes the seasonal dependence of the spread
   (e.g. summer precipitation varies more than winter precipitation in mm).
3. For each model, variable and horizon h, take the empirical alpha/2 and 1-alpha/2
   quantiles of e, pooling horizons h-p..h+p to stabilise the estimate.
4. Interval = [pred + q_lo * sd30, pred + q_hi * sd30], then physical limits are applied
   (precipitation >= 0, sunshine within astronomical day length).

Because quantiles of the empirical error distribution are used, asymmetric errors (e.g.
right-skewed precipitation) produce asymmetric intervals. Coverage is verified on the
chronological test period, never assumed.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd


class ResidualIntervalCalibrator:
    def __init__(self, level: float = 0.8, horizon_pooling: int = 1, min_samples: int = 60):
        self.level = level
        self.pool = horizon_pooling
        self.min_samples = min_samples
        self.table: dict[tuple[str, str, int], dict] = {}

    def fit(self, residuals: pd.DataFrame) -> "ResidualIntervalCalibrator":
        """residuals needs columns: model, variable, horizon, obs, pred, std30."""
        df = residuals.dropna(subset=["obs", "pred", "std30"]).copy()
        df = df[df["std30"] > 0]
        df["e"] = (df["obs"] - df["pred"]) / df["std30"]
        a = (1 - self.level) / 2
        self.table = {}
        for (model, var), g in df.groupby(["model", "variable"]):
            for h in sorted(g["horizon"].unique()):
                sel = g[(g["horizon"] >= h - self.pool) & (g["horizon"] <= h + self.pool)]["e"]
                if len(sel) < self.min_samples:
                    continue
                self.table[(model, var, int(h))] = {
                    "q_lo": float(np.quantile(sel, a)), "q_hi": float(np.quantile(sel, 1 - a)),
                    "n": int(len(sel))}
        return self

    def has(self, model: str, var: str, h: int) -> bool:
        return (model, var, int(h)) in self.table

    def bounds(self, model: str, var: str, h: int, pred: np.ndarray, std30: np.ndarray
               ) -> tuple[np.ndarray, np.ndarray]:
        key = (model, var, int(h))
        if key not in self.table:
            nan = np.full(np.shape(pred), np.nan)
            return nan, nan
        q = self.table[key]
        return np.asarray(pred) + q["q_lo"] * np.asarray(std30), np.asarray(pred) + q["q_hi"] * np.asarray(std30)

    def to_json(self) -> str:
        return json.dumps({"level": self.level, "pool": self.pool, "min_samples": self.min_samples,
                           "table": [{"model": k[0], "variable": k[1], "horizon": k[2], **v}
                                     for k, v in self.table.items()]}, indent=1)

    @classmethod
    def from_json(cls, text: str) -> "ResidualIntervalCalibrator":
        d = json.loads(text)
        obj = cls(d["level"], d["pool"], d["min_samples"])
        obj.table = {(r["model"], r["variable"], int(r["horizon"])): {"q_lo": r["q_lo"], "q_hi": r["q_hi"], "n": r["n"]}
                     for r in d["table"]}
        return obj


def apply_intervals(preds: pd.DataFrame, calibrator: ResidualIntervalCalibrator, fb=None) -> pd.DataFrame:
    """Add lo/hi columns to a prediction frame (with physical limits)."""
    from src.models.constraints import enforce_limits

    out = preds.copy()
    out["lo"], out["hi"] = np.nan, np.nan
    for (model, var, h), g in out.groupby(["model", "variable", "horizon"]):
        lo, hi = calibrator.bounds(model, var, h, g["pred"].to_numpy(), g["std30"].to_numpy())
        daylight = fb.max_daylight(g["target_index"].to_numpy()) if (fb is not None and var == "sunshine_total") else None
        out.loc[g.index, "lo"] = enforce_limits(var, lo, daylight)
        out.loc[g.index, "hi"] = enforce_limits(var, hi, daylight)
    return out
