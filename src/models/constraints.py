"""Physical plausibility constraints applied to every prediction and interval bound."""
from __future__ import annotations

import numpy as np


def enforce_limits(var: str, values: np.ndarray, max_daylight: np.ndarray | None = None) -> np.ndarray:
    v = np.asarray(values, dtype=float).copy()
    if var in ("precip_total", "wind_mean", "rh_mean", "cloud_mean", "radiation_mean"):
        v = np.maximum(v, 0.0)
    if var in ("rh_mean", "cloud_mean"):
        v = np.minimum(v, 100.0)
    if var == "sunshine_total":
        v = np.maximum(v, 0.0)
        if max_daylight is not None:
            v = np.minimum(v, np.asarray(max_daylight, dtype=float))
    return v
