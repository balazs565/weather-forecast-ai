"""Feature construction for the tabular (XGBoost) and sequence (LSTM) models.

Conventions
-----------
* Months are addressed by integer position ``i`` on the continuous monthly index.
* A forecast is *issued* at month ``t`` (the latest complete observed month) for target
  month ``t+h``, h = 1..18 (direct multi-horizon strategy, no recursion).
* Every feature for issue month ``t`` uses observations with index <= t only.
* ML targets are standardized anomalies relative to the 30-year climatology available at the
  issue date: ``z = (x[t+h] - clim30) / sd30``. The prediction in physical units is
  ``clim30 + z_hat * sd30``. A model that predicts z_hat = 0 reproduces the Clim-30 baseline,
  so any skill gain over climatology is directly attributable to the learned signal.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src.features.climatology import anchor_index, baseline_forecasts, same_month_stats, trailing_anomalies
from src.preprocessing.aggregate import monthly_daylight_hours

ROLL_MEAN_WINDOWS = (3, 6, 12, 24, 36, 60, 120)
ROLL_STD_WINDOWS = (12, 36)
AUX_LAGS = 3
OTHER_TARGET_LAGS = 3
MAX_WINDOW = 36


def _cyc(month: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    ang = 2 * np.pi * (np.asarray(month) - 1) / 12.0
    return np.sin(ang), np.cos(ang)


class FeatureBuilder:
    def __init__(self, monthly: pd.DataFrame, targets: list[str], auxiliary: list[str],
                 latitude: float, max_horizon: int = 18, window_years: int = 30, min_years: int = 10):
        if not isinstance(monthly.index, pd.PeriodIndex):
            raise TypeError("monthly must be indexed by a monthly PeriodIndex")
        expected = pd.period_range(monthly.index[0], monthly.index[-1], freq="M")
        if len(expected) != len(monthly):
            raise ValueError("monthly index must be continuous (reindex missing months as NaN)")
        self.monthly = monthly
        self.targets = list(targets)
        self.auxiliary = list(auxiliary)
        self.variables = self.targets + self.auxiliary
        self.latitude = latitude
        self.max_horizon = max_horizon
        self.start = monthly.index[0]
        self.n = len(monthly)
        self.x = {v: monthly[v].to_numpy(dtype=float) for v in self.variables}
        self.stats = {v: same_month_stats(self.x[v], window_years, min_years) for v in self.variables}
        self.anom, self.sanom = {}, {}
        for v in self.variables:
            self.anom[v], self.sanom[v] = trailing_anomalies(self.x[v], self.stats[v])
        self._issue_cache: dict[int, pd.DataFrame] = {}
        self._daylight_cache: dict[pd.Period, float] = {}

    # ------------------------------------------------------------------ helpers
    def period(self, i: int) -> pd.Period:
        return self.start + int(i)

    def index_of(self, period: pd.Period | str) -> int:
        p = pd.Period(period, freq="M")
        return int((p - self.start).n)

    @property
    def last_index(self) -> int:
        """Latest month with complete observations of all target variables."""
        ok = np.ones(self.n, dtype=bool)
        for v in self.targets:
            ok &= ~np.isnan(self.x[v])
        return int(np.flatnonzero(ok)[-1])

    def calendar_month(self, i: np.ndarray) -> np.ndarray:
        return ((self.start.month - 1 + np.asarray(i)) % 12) + 1

    def max_daylight(self, idx: np.ndarray) -> np.ndarray:
        out = np.empty(len(idx))
        for k, i in enumerate(np.asarray(idx)):
            p = self.period(int(i))
            if p not in self._daylight_cache:
                self._daylight_cache[p] = float(monthly_daylight_hours(pd.PeriodIndex([p]), self.latitude).iloc[0])
            out[k] = self._daylight_cache[p]
        return out

    def observed(self, var: str, idx: np.ndarray) -> np.ndarray:
        idx = np.asarray(idx)
        out = np.full(len(idx), np.nan)
        ok = (idx >= 0) & (idx < self.n)
        out[ok] = self.x[var][idx[ok]]
        return out

    # --------------------------------------------------------- issue features
    def issue_frame(self, window: int) -> pd.DataFrame:
        """Features that depend only on the issue month t (one row per t)."""
        if window in self._issue_cache:
            return self._issue_cache[window]
        cols: dict[str, np.ndarray] = {}
        for v in self.targets:
            s = pd.Series(self.sanom[v])
            for lag in range(window):
                cols[f"{v}__lag{lag}"] = s.shift(lag).to_numpy()
        for v in self.auxiliary:
            s = pd.Series(self.sanom[v])
            for lag in range(AUX_LAGS):
                cols[f"{v}__lag{lag}"] = s.shift(lag).to_numpy()
        for v in self.variables:
            s = pd.Series(self.sanom[v])
            for w in ROLL_MEAN_WINDOWS:
                cols[f"{v}__rmean{w}"] = s.rolling(w, min_periods=max(2, w // 2)).mean().to_numpy()
        for v in self.targets:
            s = pd.Series(self.sanom[v])
            for w in ROLL_STD_WINDOWS:
                cols[f"{v}__rstd{w}"] = s.rolling(w, min_periods=max(3, w // 2)).std().to_numpy()
        sin, cos = _cyc(self.calendar_month(np.arange(self.n)))
        cols["issue_month_sin"], cols["issue_month_cos"] = sin, cos
        frame = pd.DataFrame(cols)
        self._issue_cache[window] = frame
        return frame

    def first_valid_issue(self) -> int:
        """First issue month for which every model has complete inputs (used for all models)."""
        frame = self.issue_frame(MAX_WINDOW)
        ok = np.array(frame.notna().all(axis=1).to_numpy(), dtype=bool, copy=True)
        for h in range(1, self.max_horizon + 1):
            for v in self.targets:
                b = baseline_forecasts(self.stats[v], np.arange(self.n), h)
                ok &= ~np.isnan(b["clim_30"]) & ~np.isnan(b["clim_all"]) & (b["std30"] > 0)
        return int(np.flatnonzero(ok)[0])

    # ---------------------------------------------------------------- targets
    def target_block(self, var: str, issues: np.ndarray, h: int) -> dict[str, np.ndarray]:
        """Baselines, scaling statistics and standardized target for (issues, h)."""
        issues = np.asarray(issues)
        base = baseline_forecasts(self.stats[var], issues, h)
        tgt = issues + h
        obs = self.observed(var, tgt)
        with np.errstate(invalid="ignore", divide="ignore"):
            z = (obs - base["clim_30"]) / base["std30"]
        base.update({"target_index": tgt, "obs": obs, "z": z})
        return base

    # ------------------------------------------------------------ XGBoost rows
    def xgb_design(self, var: str, issues: np.ndarray, window: int,
                   horizons: list[int] | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
        """Long-format design matrix: one row per (issue month, horizon).

        Returns (X, meta) where meta holds issue/target indices, horizon, the observed value,
        the standardized target z, climatology and scale needed to back-transform predictions.
        """
        horizons = horizons or list(range(1, self.max_horizon + 1))
        issues = np.asarray(issues)
        base = self.issue_frame(window)
        own = [f"{var}__lag{lag}" for lag in range(window)]
        others = [f"{v}__lag{lag}" for v in self.targets if v != var for lag in range(OTHER_TARGET_LAGS)]
        aux = [f"{v}__lag{lag}" for v in self.auxiliary for lag in range(AUX_LAGS)]
        rolling = [c for c in base.columns if "__rmean" in c or "__rstd" in c]
        issue_cols = own + others + aux + rolling + ["issue_month_sin", "issue_month_cos"]
        issue_part = base.iloc[issues][issue_cols].to_numpy()

        blocks, metas = [], []
        sanom = self.sanom[var]
        for h in horizons:
            tb = self.target_block(var, issues, h)
            j = anchor_index(issues, h)
            tgt_month = self.calendar_month(issues + h)
            sin, cos = _cyc(tgt_month)
            std = tb["std30"]
            with np.errstate(invalid="ignore", divide="ignore"):
                hp = np.column_stack([
                    np.full(len(issues), h, dtype=float), sin, cos,
                    tb["clim_30"], std,
                    (tb["clim_all"] - tb["clim_30"]) / std,
                    (tb["trend_30"] - tb["clim_30"]) / std,
                    tb["slope30"] * 10.0 / std,
                    sanom[j],
                    np.nanmean(np.column_stack([sanom[j], sanom[np.maximum(j - 12, 0)],
                                                sanom[np.maximum(j - 24, 0)]]), axis=1),
                ])
            blocks.append(np.hstack([issue_part, hp]))
            metas.append(pd.DataFrame({
                "issue_index": issues, "target_index": issues + h, "horizon": h,
                "target_month": tgt_month, "obs": tb["obs"], "z": tb["z"],
                "clim_30": tb["clim_30"], "std30": std, "clim_all": tb["clim_all"], "trend_30": tb["trend_30"],
            }))
        h_cols = ["horizon", "target_month_sin", "target_month_cos", "target_clim30", "target_sd30",
                  "target_climall_gap", "target_trend_gap", "target_slope_decade",
                  "last_same_month_anom", "last3_same_month_anom"]
        X = pd.DataFrame(np.vstack(blocks), columns=issue_cols + h_cols)
        meta = pd.concat(metas, ignore_index=True)
        return X, meta

    # --------------------------------------------------------------- LSTM data
    def sequence_channels(self) -> tuple[np.ndarray, list[str]]:
        names, chans = [], []
        for v in self.variables:
            names.append(f"{v}__sanom")
            chans.append(self.sanom[v])
        for v in self.targets:
            names.append(f"{v}__rmean120")
            chans.append(pd.Series(self.sanom[v]).rolling(120, min_periods=60).mean().to_numpy())
        sin, cos = _cyc(self.calendar_month(np.arange(self.n)))
        names += ["month_sin", "month_cos"]
        chans += [sin, cos]
        return np.column_stack(chans), names

    def lstm_arrays(self, issues: np.ndarray, window: int) -> dict[str, np.ndarray]:
        """Sequence inputs [n, window, C], static inputs [n, 12*T], targets/mask [n, H, T]."""
        issues = np.asarray(issues)
        chans, names = self.sequence_channels()
        chans = np.nan_to_num(chans, nan=0.0)  # missing anomaly == climatology (documented)
        X = np.stack([chans[t - window + 1: t + 1] for t in issues]).astype(np.float32)
        H, T = self.max_horizon, len(self.targets)
        Y = np.full((len(issues), H, T), np.nan, dtype=np.float32)
        clim = np.full((len(issues), H, T), np.nan)
        std = np.full((len(issues), H, T), np.nan)
        static = np.zeros((len(issues), 12 * T), dtype=np.float32)
        for k, v in enumerate(self.targets):
            for h in range(1, H + 1):
                tb = self.target_block(v, issues, h)
                Y[:, h - 1, k] = tb["z"]
                clim[:, h - 1, k] = tb["clim_30"]
                std[:, h - 1, k] = tb["std30"]
                if h <= 12:
                    with np.errstate(invalid="ignore", divide="ignore"):
                        static[:, k * 12 + h - 1] = np.nan_to_num(tb["slope30"] * 10.0 / tb["std30"])
        mask = ~np.isnan(Y)
        return {"X": X, "static": static, "Y": np.nan_to_num(Y), "mask": mask,
                "clim30": clim, "std30": std, "channel_names": names}
