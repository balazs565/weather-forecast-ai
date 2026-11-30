"""Long-term prediction engine used by the dashboard and the final training stage.

Given a target month, the engine
1. determines the latest complete observed month (= issue month),
2. computes the horizon h = target - issue (in months),
3. builds the leakage-free inputs from observations up to the issue month,
4. runs the trained models (h <= 18) or, beyond the validated range, only the climatological
   reference with an explicit warning,
5. attaches empirically calibrated prediction intervals and the backtest skill of that model,
   variable and horizon so the user can judge whether the estimate beats climatology.
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from src.config import TARGET_META
from src.evaluation.intervals import ResidualIntervalCalibrator, apply_intervals
from src.features.climatology import baseline_forecasts
from src.models.baselines import BASELINES, baseline_predictions
from src.models.constraints import enforce_limits
from src.models.lstm_model import LSTMForecaster
from src.models.xgb_model import XGBForecaster
from src.training.common import make_context
from src.visualization.style import MONTHS_HU_FULL

log = logging.getLogger(__name__)

HORIZON_BANDS = [("1", 1, 1), ("2-3", 2, 3), ("4-6", 4, 6), ("7-12", 7, 12), ("13-18", 13, 18)]
EXTENDED_MAX_HORIZON = 60


def band_of(h: int) -> str:
    for name, lo, hi in HORIZON_BANDS:
        if lo <= h <= hi:
            return name
    return "beyond"


@dataclass
class TargetForecast:
    target_month: pd.Period
    issue_month: pd.Period
    horizon: int
    status: str  # "observed" | "forecast" | "extended" | "out_of_range"
    table: pd.DataFrame = field(default_factory=pd.DataFrame)
    warnings: list[str] = field(default_factory=list)


class ForecastEngine:
    def __init__(self, ctx, models: dict, calibrator: ResidualIntervalCalibrator, manifest: dict,
                 skill: pd.DataFrame | None, bootstrap: pd.DataFrame | None):
        self.ctx, self.fb, self.models = ctx, ctx.fb, models
        self.calibrator, self.manifest = calibrator, manifest
        self.skill, self.bootstrap = skill, bootstrap
        self.issue_index = self.fb.last_index
        self.max_horizon = ctx.cfg["horizons"]["max"]
        self._cache: pd.DataFrame | None = None

    # ------------------------------------------------------------------ loading
    @classmethod
    def load(cls, location_key: str) -> "ForecastEngine":
        ctx = make_context(location_key)
        art = ctx.dirs["artifacts"]
        manifest_path = art / "manifest.json"
        if not manifest_path.exists():
            raise FileNotFoundError(
                f"No trained models for '{location_key}'. Run: python -m src.pipeline all --location {location_key}")
        manifest = json.loads(manifest_path.read_text("utf-8"))
        models = {}
        for var in ctx.cfg["targets"]:
            p = ctx.dirs["models"] / f"xgboost_{var}.joblib"
            if p.exists():
                models[("xgboost", var)] = XGBForecaster.load(p)
        lstm_path = ctx.dirs["models"] / "lstm.pt"
        if lstm_path.exists():
            models[("lstm", None)] = LSTMForecaster.load(lstm_path)
        calibrator = ResidualIntervalCalibrator.from_json((art / "intervals.json").read_text("utf-8"))
        res = ctx.dirs["results"]
        skill = pd.read_csv(res / "metrics_by_horizon.csv") if (res / "metrics_by_horizon.csv").exists() else None
        boot = pd.read_csv(res / "skill_bootstrap.csv") if (res / "skill_bootstrap.csv").exists() else None
        return cls(ctx, models, calibrator, manifest, skill, boot)

    # ----------------------------------------------------------------- helpers
    @property
    def issue_month(self) -> pd.Period:
        return self.fb.period(self.issue_index)

    @property
    def available_models(self) -> list[str]:
        names = {k[0] for k in self.models}
        return [m for m in ("xgboost", "lstm") if m in names] + list(BASELINES)

    def horizon_for(self, year: int, month: int) -> int:
        return int((pd.Period(year=year, month=month, freq="M") - self.issue_month).n)

    def skill_for(self, model: str, var: str, h: int) -> dict:
        out = {"mae_skill": np.nan, "ci_low": np.nan, "ci_high": np.nan, "p_not_better": np.nan, "band": band_of(h)}
        if self.skill is not None:
            r = self.skill[(self.skill.model == model) & (self.skill.variable == var) & (self.skill.horizon == h)]
            if len(r):
                out["mae_skill"] = float(r["MAE_skill"].iloc[0])
                out["backtest_mae"] = float(r["MAE"].iloc[0])
                out["backtest_coverage"] = float(r["coverage"].iloc[0]) if "coverage" in r else np.nan
        if self.bootstrap is not None and model != "clim_30":
            b = self.bootstrap
            if "reference" in b:
                b = b[b.reference == "clim_30"]
            r = b[(b.model == model) & (b.variable == var) & (b.horizon_band == band_of(h))]
            if len(r):
                out.update({k: float(r[k].iloc[0]) for k in ("ci_low", "ci_high", "p_not_better")})
        return out

    # --------------------------------------------------------------- forecasts
    def forecast_all(self) -> pd.DataFrame:
        """All models, all horizons 1..max_horizon from the current issue month."""
        if self._cache is not None:
            return self._cache
        issues = np.array([self.issue_index])
        H = list(range(1, self.max_horizon + 1))
        parts = [baseline_predictions(self.fb, issues, H)]
        for m in self.models.values():
            parts.append(m.predict(self.fb, issues, H))
        df = apply_intervals(pd.concat(parts, ignore_index=True), self.calibrator, self.fb)
        tb = {}
        for var in self.ctx.cfg["targets"]:
            for h in H:
                b = baseline_forecasts(self.fb.stats[var], issues, h)
                tb[(var, h)] = (float(b["clim_all"][0]), float(b["std30"][0]))
        df["clim_all"] = [tb[(v, h)][0] for v, h in zip(df.variable, df.horizon)]
        df["target_month"] = [str(self.fb.period(i)) for i in df.target_index]
        df["issue_month"] = str(self.issue_month)
        sk = [self.skill_for(m, v, h) for m, v, h in zip(df.model, df.variable, df.horizon)]
        df["backtest_mae_skill"] = [s["mae_skill"] for s in sk]
        df["skill_ci_low"] = [s["ci_low"] for s in sk]
        df["skill_ci_high"] = [s["ci_high"] for s in sk]
        df["p_not_better"] = [s["p_not_better"] for s in sk]
        df["backtest_coverage"] = [s.get("backtest_coverage", np.nan) for s in sk]
        self._cache = df.drop(columns=["obs"])
        return self._cache

    def _extended(self, h: int) -> pd.DataFrame:
        """Climatological reference only (beyond the validated horizon)."""
        issues = np.array([self.issue_index])
        rows = []
        for var in self.ctx.cfg["targets"]:
            b = baseline_forecasts(self.fb.stats[var], issues, h)
            daylight = self.fb.max_daylight(issues + h) if var == "sunshine_total" else None
            for name in ("clim_30", "trend_30", "clim_all"):
                pred = enforce_limits(var, b[name], daylight)
                # Intervals: the horizon-18 calibration of the same model (approximation, flagged in the UI).
                lo, hi = self.calibrator.bounds(name, var, self.max_horizon, pred, b["std30"])
                rows.append({"model": name, "variable": var, "horizon": h, "pred": float(pred[0]),
                             "lo": float(enforce_limits(var, lo, daylight)[0]),
                             "hi": float(enforce_limits(var, hi, daylight)[0]),
                             "clim_30": float(b["clim_30"][0]), "clim_all": float(b["clim_all"][0]),
                             "std30": float(b["std30"][0])})
        return pd.DataFrame(rows)

    def forecast_target(self, year: int, month: int) -> TargetForecast:
        target = pd.Period(year=year, month=month, freq="M")
        h = self.horizon_for(year, month)
        res = TargetForecast(target_month=target, issue_month=self.issue_month, horizon=h, status="forecast")
        if h <= 0:
            res.status = "observed"
            i = self.fb.index_of(target)
            if i < 0:
                res.status = "out_of_range"
                res.warnings.append("A kiválasztott hónap az adatsor kezdete előtt van.")
                return res
            rows = [{"variable": v, "obs": float(self.fb.x[v][i])} for v in self.ctx.cfg["targets"]]
            res.table = pd.DataFrame(rows)
            res.warnings.append(f"{target.year}. {MONTHS_HU_FULL[target.month - 1]} már megfigyelt hónap; "
                                "a reanalízis értékei láthatók.")
            return res
        if h > EXTENDED_MAX_HORIZON:
            res.status = "out_of_range"
            res.warnings.append(f"A {h} hónapos horizont kívül esik a támogatott tartományon "
                                f"(modellek: 1–{self.max_horizon} hónap; klimatológia: legfeljebb "
                                f"{EXTENDED_MAX_HORIZON} hónap).")
            return res
        if h > self.max_horizon:
            res.status = "extended"
            res.table = self._extended(h)
            res.warnings.append(
                f"A horizont ({h} hónap) túl van a validált 1–{self.max_horizon} hónapos tartományon. "
                "A gépi tanulási modellek ki vannak kapcsolva; csak a klimatológiai várható érték látható, a "
                f"{self.max_horizon} hónapos kalibrációból átvett intervallummal (ezen a horizonton nem ellenőrzött).")
            return res
        df = self.forecast_all()
        res.table = df[df.horizon == h].reset_index(drop=True)
        return res

    def plain_language(self, var: str, row: pd.Series) -> str:
        meta = TARGET_META[var]
        level = int(round(self.calibrator.level * 100))
        if np.isnan(row.get("lo", np.nan)):
            return f"{meta['label']}: {row['pred']:.1f} {meta['unit']} (no calibrated interval available)."
        return (f"{meta['label']}: about {row['pred']:.1f} {meta['unit']}, with an estimated {level}% prediction "
                f"interval of {row['lo']:.1f}–{row['hi']:.1f} {meta['unit']}. In comparable backtests, roughly "
                f"{100 - level}% of outcomes fell outside such intervals.")
