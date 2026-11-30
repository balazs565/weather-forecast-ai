"""Build and load the monthly dataset of a location."""
from __future__ import annotations

import json
import logging

import pandas as pd

from src.config import get_location, load_experiment_config, location_dirs
from src.data_collection.openmeteo import download_hourly, save_grid_metadata
from src.preprocessing.aggregate import hourly_to_monthly

log = logging.getLogger(__name__)


def build_monthly_dataset(location_key: str, force_download: bool = False) -> pd.DataFrame:
    cfg = load_experiment_config()["data"]
    loc = get_location(location_key)
    dirs = location_dirs(location_key)
    hourly = download_hourly(loc, start_date=cfg["start_date"], product=cfg["product"],
                             chunk_years=cfg["chunk_years"], force=force_download)
    save_grid_metadata(loc, hourly)
    monthly, report = hourly_to_monthly(hourly, tz=loc.timezone, latitude=loc.latitude,
                                        min_coverage=cfg["min_hour_coverage"])
    start = pd.Period(cfg["start_date"][:7], freq="M")
    monthly = monthly.loc[monthly.index >= start]
    report["first_month"] = str(monthly.index[0])
    report["hourly_records"] = int(len(hourly))
    out = monthly.copy()
    out.index = out.index.astype(str)
    out.to_csv(dirs["processed"] / "monthly.csv", float_format="%.5g")
    (dirs["processed"] / "quality_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), "utf-8")
    log.info("Monthly dataset: %d months (%s .. %s)", len(monthly), monthly.index[0], monthly.index[-1])
    return monthly


def load_monthly(location_key: str) -> pd.DataFrame:
    path = location_dirs(location_key)["processed"] / "monthly.csv"
    if not path.exists():
        raise FileNotFoundError(
            f"No processed data for '{location_key}'. Run: python -m src.pipeline data --location {location_key}")
    df = pd.read_csv(path, index_col=0)
    df.index = pd.PeriodIndex(df.index, freq="M", name="month")
    full = pd.period_range(df.index[0], df.index[-1], freq="M")
    if len(full) != len(df):
        df = df.reindex(full)
    return df


def load_quality_report(location_key: str) -> dict:
    path = location_dirs(location_key)["processed"] / "quality_report.json"
    return json.loads(path.read_text("utf-8")) if path.exists() else {}


def load_source_metadata(location_key: str) -> dict:
    path = location_dirs(location_key)["processed"] / "source_metadata.json"
    return json.loads(path.read_text("utf-8")) if path.exists() else {}
