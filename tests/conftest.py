"""Shared fixtures. Synthetic data is used ONLY inside tests to check code behaviour."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

TARGETS = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]
AUX = ["rh_mean", "pressure_mean", "cloud_mean", "radiation_mean"]


def make_monthly(start="1950-01", end="2009-12", seed=0) -> pd.DataFrame:
    idx = pd.period_range(start, end, freq="M")
    n = len(idx)
    rng = np.random.default_rng(seed)
    m = idx.month.to_numpy()
    season = np.sin(2 * np.pi * (m - 4) / 12)
    years = np.arange(n) / 12.0
    noise = rng.normal(0, 1, n)
    persist = np.zeros(n)
    for i in range(1, n):
        persist[i] = 0.3 * persist[i - 1] + noise[i]
    df = pd.DataFrame({
        "temp_mean": 10 + 11 * season + 0.02 * years + 1.5 * persist,
        "precip_total": rng.gamma(2.0, 30.0, n) * (1 + 0.3 * season),
        "wind_mean": 9 + 0.8 * np.cos(2 * np.pi * m / 12) + rng.normal(0, 0.7, n),
        "sunshine_total": np.clip(250 + 120 * season + rng.normal(0, 30, n), 20, 260 + 120 * season + 100),
        "rh_mean": 75 - 8 * season + rng.normal(0, 3, n),
        "pressure_mean": 1005 + rng.normal(0, 3, n),
        "cloud_mean": 60 - 10 * season + rng.normal(0, 8, n),
        "radiation_mean": 140 + 100 * season + rng.normal(0, 10, n),
    }, index=idx)
    df.index.name = "month"
    return df


@pytest.fixture(scope="session")
def monthly() -> pd.DataFrame:
    return make_monthly()


@pytest.fixture(scope="session")
def builder(monthly):
    from src.features.build import FeatureBuilder
    return FeatureBuilder(monthly, TARGETS, AUX, latitude=47.79, max_horizon=18)


@pytest.fixture(scope="session")
def small_lstm_cfg() -> dict:
    return {"num_layers": 2, "dropout": 0.2, "learning_rate": 0.001, "weight_decay": 0.0, "batch_size": 64,
            "max_epochs": 3, "patience": 2, "grad_clip": 1.0, "inner_validation_fraction": 0.25,
            "ensemble_seeds": [1], "refit_full": True, "num_threads": 2}


@pytest.fixture(scope="session")
def xgb_fixed() -> dict:
    return {"learning_rate": 0.1, "subsample": 0.8, "colsample_bytree": 0.8, "inner_validation_fraction": 0.25,
            "n_estimators_max": 30, "early_stopping_rounds": 10, "tree_method": "hist", "n_jobs": 2}
