"""Model B: XGBoost direct multi-horizon regressor (one model per target variable).

The forecast horizon is an input feature, so one regressor covers h = 1..18 without
recursion. The regression target is the standardized anomaly relative to the 30-year
climatology available at the issue date (see src/features/build.py).
"""
from __future__ import annotations

import logging

import joblib
import numpy as np
import pandas as pd
from xgboost import XGBRegressor

from src.features.build import FeatureBuilder
from src.models.constraints import enforce_limits

log = logging.getLogger(__name__)


def training_rows(fb: FeatureBuilder, var: str, window: int, first_issue: int, cutoff: int,
                  horizons: list[int]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Rows whose target month is <= cutoff (i.e. observed at the training cutoff)."""
    issues = np.arange(first_issue, cutoff)
    X, meta = fb.xgb_design(var, issues, window, horizons)
    keep = (meta["target_index"] <= cutoff) & meta["z"].notna()
    return X.loc[keep].reset_index(drop=True), meta.loc[keep].reset_index(drop=True)


class XGBForecaster:
    def __init__(self, var: str, window: int, params: dict, fixed: dict, seed: int = 42):
        self.var = var
        self.window = window
        self.params = dict(params)
        self.fixed = dict(fixed)
        self.seed = seed
        self.model: XGBRegressor | None = None
        self.best_iteration: int | None = None
        self.feature_names: list[str] | None = None
        self.trained_cutoff: int | None = None

    def _make(self, n_estimators: int, early_stopping: int | None) -> XGBRegressor:
        f = self.fixed
        # The CPU 'hist' algorithm with a fixed random_state is reproducible (checked in tests).
        return XGBRegressor(
            n_estimators=n_estimators, learning_rate=f["learning_rate"], subsample=f["subsample"],
            colsample_bytree=f["colsample_bytree"], tree_method=f["tree_method"], n_jobs=f["n_jobs"],
            random_state=self.seed, objective="reg:squarederror", early_stopping_rounds=early_stopping,
            **self.params)

    def fit(self, fb: FeatureBuilder, first_issue: int, cutoff: int, horizons: list[int]) -> "XGBForecaster":
        """Early stopping on a chronological inner split, then refit on all rows <= cutoff."""
        inner_val_fraction = self.fixed.get("inner_validation_fraction", 0.25)
        X, meta = training_rows(fb, self.var, self.window, first_issue, cutoff, horizons)
        split = first_issue + int((1 - inner_val_fraction) * (cutoff - first_issue))
        inner_tr = (meta["target_index"] <= split).to_numpy()
        inner_va = (meta["issue_index"] > split).to_numpy()
        probe = self._make(self.fixed["n_estimators_max"], self.fixed["early_stopping_rounds"])
        probe.fit(X[inner_tr], meta["z"][inner_tr], eval_set=[(X[inner_va], meta["z"][inner_va])], verbose=False)
        self.best_iteration = int(probe.best_iteration) + 1
        self.model = self._make(self.best_iteration, None)
        self.model.fit(X, meta["z"], verbose=False)
        self.feature_names = list(X.columns)
        self.trained_cutoff = cutoff
        return self

    def predict(self, fb: FeatureBuilder, issues: np.ndarray, horizons: list[int]) -> pd.DataFrame:
        if self.model is None:
            raise RuntimeError("Model is not fitted")
        X, meta = fb.xgb_design(self.var, np.asarray(issues), self.window, horizons)
        if list(X.columns) != self.feature_names:
            raise ValueError("Feature columns differ from those used in training")
        z_hat = self.model.predict(X)
        pred = meta["clim_30"].to_numpy() + z_hat * meta["std30"].to_numpy()
        daylight = fb.max_daylight(meta["target_index"].to_numpy()) if self.var == "sunshine_total" else None
        out = meta[["issue_index", "target_index", "horizon", "obs", "std30", "clim_30"]].copy()
        out["variable"] = self.var
        out["model"] = "xgboost"
        out["pred"] = enforce_limits(self.var, pred, daylight)
        return out

    def feature_importance(self, top: int = 25) -> pd.Series:
        imp = pd.Series(self.model.get_booster().get_score(importance_type="gain"))
        return imp.sort_values(ascending=False).head(top)

    def save(self, path) -> None:
        joblib.dump({"var": self.var, "window": self.window, "params": self.params, "fixed": self.fixed,
                     "seed": self.seed, "model": self.model, "best_iteration": self.best_iteration,
                     "feature_names": self.feature_names, "trained_cutoff": self.trained_cutoff}, path)

    @classmethod
    def load(cls, path) -> "XGBForecaster":
        d = joblib.load(path)
        obj = cls(d["var"], d["window"], d["params"], d["fixed"], d["seed"])
        obj.model, obj.best_iteration = d["model"], d["best_iteration"]
        obj.feature_names, obj.trained_cutoff = d["feature_names"], d["trained_cutoff"]
        return obj
