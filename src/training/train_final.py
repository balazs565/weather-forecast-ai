"""Train the production models on all available data and save every artifact needed for inference."""
from __future__ import annotations

import json
import logging
import platform
from datetime import datetime, timezone

import pandas as pd

from src.evaluation.backtest import fit_models
from src.evaluation.intervals import ResidualIntervalCalibrator
from src.training.common import load_selected_config, make_context

log = logging.getLogger(__name__)


def train_final_models(location_key: str, include_lstm: bool = True) -> dict:
    ctx = make_context(location_key)
    cfg, fb = ctx.cfg, ctx.fb
    selected = load_selected_config(ctx)
    last = fb.last_index
    models = fit_models(ctx, selected, last, include_lstm)

    mdir, sdir = ctx.dirs["models"], ctx.dirs["scalers"]
    for (name, var), m in models.items():
        if name == "xgboost":
            m.save(mdir / f"xgboost_{var}.joblib")
            m.feature_importance(40).rename("gain").to_csv(ctx.dirs["results"] / f"xgb_importance_{var}.csv")
        else:
            m.save(mdir / "lstm.pt")
            # The scaler is also stored inside lstm.pt; a separate copy documents it explicitly.
            pd.DataFrame({"channel": m.channel_names, "mean": m.scaler["x_mean"], "std": m.scaler["x_std"]}).to_csv(
                sdir / "lstm_channel_scaler.csv", index=False)

    # Interval calibration from ALL out-of-sample residuals (validation + rolling backtest).
    res = ctx.dirs["results"]
    pool = [pd.read_csv(res / "validation_predictions.csv")]
    bt_path = res / "backtest_predictions.csv"
    if bt_path.exists():
        pool.append(pd.read_csv(bt_path))
    pool = pd.concat(pool, ignore_index=True)
    icfg = cfg["intervals"]
    calib = ResidualIntervalCalibrator(icfg["level"], icfg["horizon_pooling"], icfg["min_calibration_samples"]).fit(pool)
    (ctx.dirs["artifacts"] / "intervals.json").write_text(calib.to_json(), "utf-8")

    import sklearn
    import torch
    import xgboost
    manifest = {
        "location": location_key,
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "data_first_month": str(fb.period(0)),
        "last_observed_month": str(fb.period(last)),
        "issue_month": str(fb.period(last)),
        "training_first_issue": str(fb.period(ctx.first_issue)),
        "max_horizon": cfg["horizons"]["max"],
        "models": sorted({k[0] for k in models}) + ["clim_all", "clim_30", "trend_30"],
        "selected_config": selected,
        "xgb_trees": {var: m.best_iteration for (n, var), m in models.items() if n == "xgboost"},
        "lstm_best_epochs": next((m.best_epochs for (n, _), m in models.items() if n == "lstm"), None),
        "interval_level": icfg["level"],
        "versions": {"python": platform.python_version(), "xgboost": xgboost.__version__,
                     "torch": torch.__version__, "sklearn": sklearn.__version__, "pandas": pd.__version__},
    }
    (ctx.dirs["artifacts"] / "manifest.json").write_text(json.dumps(manifest, indent=2), "utf-8")
    log.info("Saved production models for issue month %s", manifest["issue_month"])

    from src.forecasting.engine import ForecastEngine
    engine = ForecastEngine.load(location_key)
    fc = engine.forecast_all()
    fc.to_csv(res / f"forecast_issued_{manifest['issue_month']}.csv", index=False, float_format="%.5g")
    return manifest
