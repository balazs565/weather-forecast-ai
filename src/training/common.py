"""Shared setup for the training / evaluation stages."""
from __future__ import annotations

import json
from dataclasses import dataclass
from itertools import product

import numpy as np

from src.config import Location, get_location, load_experiment_config, location_dirs
from src.features.build import FeatureBuilder
from src.preprocessing.dataset import load_monthly


@dataclass
class Context:
    cfg: dict
    location: Location
    fb: FeatureBuilder
    first_issue: int
    horizons: list[int]
    dirs: dict

    def idx(self, period: str) -> int:
        return self.fb.index_of(period)


def make_context(location_key: str) -> Context:
    cfg = load_experiment_config()
    loc = get_location(location_key)
    monthly = load_monthly(location_key)
    fb = FeatureBuilder(monthly, cfg["targets"], cfg["auxiliary"], latitude=loc.latitude,
                        max_horizon=cfg["horizons"]["max"], window_years=cfg["climatology"]["window_years"],
                        min_years=cfg["climatology"]["min_years"])
    return Context(cfg=cfg, location=loc, fb=fb, first_issue=fb.first_valid_issue(),
                   horizons=list(range(1, cfg["horizons"]["max"] + 1)), dirs=location_dirs(location_key))


def xgb_grid(cfg: dict) -> list[dict]:
    grid = cfg["xgboost"]["grid"]
    keys = list(grid)
    return [dict(zip(keys, vals)) for vals in product(*(grid[k] for k in keys))]


def selected_config_path(ctx: Context):
    return ctx.dirs["artifacts"] / "selected_config.json"


def load_selected_config(ctx: Context) -> dict:
    path = selected_config_path(ctx)
    if not path.exists():
        raise FileNotFoundError(f"Run the tuning stage first: python -m src.pipeline tune --location {ctx.location.key}")
    return json.loads(path.read_text("utf-8"))


def add_period_columns(df, fb: FeatureBuilder):
    """Human-readable issue/target months and target calendar year/month."""
    out = df.copy()
    out["issue_month"] = [str(fb.period(i)) for i in out["issue_index"]]
    out["target_month"] = [str(fb.period(i)) for i in out["target_index"]]
    out["target_year"] = [fb.period(i).year for i in out["target_index"]]
    out["target_calendar_month"] = fb.calendar_month(out["target_index"].to_numpy())
    return out


def seed_everything(seed: int) -> None:
    import random

    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
