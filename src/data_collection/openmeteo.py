"""Open-Meteo Historical Weather API client (ERA5 reanalysis) with local caching and retries.

API reference: https://open-meteo.com/en/docs/historical-weather-api

Variable semantics (verified against the API response units, see docs/data_sources.md):

=====================  ==========  =======================================================
API variable           Unit        Temporal semantics of an hourly value stamped at T
=====================  ==========  =======================================================
temperature_2m         °C          instantaneous value at T
precipitation          mm          sum over the preceding hour (T-1h, T]
wind_speed_10m         km/h        instantaneous value at T
sunshine_duration      s           seconds of sunshine in the preceding hour (DNI > 120 W/m²)
relative_humidity_2m   %           instantaneous value at T
surface_pressure       hPa         instantaneous value at T
cloud_cover            %           instantaneous value at T
shortwave_radiation    W/m²        mean over the preceding hour (T-1h, T]
=====================  ==========  =======================================================
"""
from __future__ import annotations

import json
import logging
import time
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import requests

from src.config import Location, location_dirs

log = logging.getLogger(__name__)

ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"


@dataclass(frozen=True)
class ApiVariable:
    api_name: str
    name: str
    unit: str
    accumulated: bool  # True if the value describes the preceding hour


HOURLY_VARIABLES: list[ApiVariable] = [
    ApiVariable("temperature_2m", "temp", "°C", False),
    ApiVariable("precipitation", "precip", "mm", True),
    ApiVariable("wind_speed_10m", "wind", "km/h", False),
    ApiVariable("sunshine_duration", "sunshine", "s", True),
    ApiVariable("relative_humidity_2m", "rh", "%", False),
    ApiVariable("surface_pressure", "pressure", "hPa", False),
    ApiVariable("cloud_cover", "cloud", "%", False),
    ApiVariable("shortwave_radiation", "radiation", "W/m²", True),
]
VARIABLE_BY_API = {v.api_name: v for v in HOURLY_VARIABLES}
ACCUMULATED = [v.name for v in HOURLY_VARIABLES if v.accumulated]
INSTANTANEOUS = [v.name for v in HOURLY_VARIABLES if not v.accumulated]


class DataUnavailableError(RuntimeError):
    """Raised when the API cannot deliver the requested data. Never replaced by synthetic data."""


class QuotaExceededError(DataUnavailableError):
    """The free API's daily quota is used up. Cached chunks are kept; re-run later to resume."""


def _rate_limit_delay(reason: str, attempt: int) -> float:
    """Seconds to wait for a 429 response, based on which free-tier limit was hit.

    Open-Meteo counts long or many-variable requests as several calls (a 5-year hourly chunk
    is on the order of a hundred calls), so a full 76-year download can reach the minutely or
    hourly limit. The daily limit cannot be waited out sensibly inside one run.
    """
    text = (reason or "").lower()
    if "daily" in text:
        raise QuotaExceededError(
            f"Open-Meteo daily request limit reached ({reason}). Downloaded chunks are cached; "
            "run the same command again tomorrow to resume.")
    if "hourly" in text:
        return 15 * 60.0
    return 65.0 if attempt < 3 else 120.0


def _request_with_retry(params: dict, max_attempts: int = 8, base_delay: float = 5.0,
                        session: requests.Session | None = None) -> dict:
    sess = session or requests.Session()
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            resp = sess.get(ARCHIVE_URL, params=params, timeout=180)
            if resp.status_code == 200:
                payload = resp.json()
                if payload.get("error"):
                    raise DataUnavailableError(f"Open-Meteo error: {payload.get('reason')}")
                return payload
            try:
                reason = resp.json().get("reason")
            except ValueError:
                reason = resp.text[:300]
            if resp.status_code == 400:
                # Bad request is not transient - surface the API's explanation.
                raise DataUnavailableError(f"Open-Meteo rejected the request (400): {reason}")
            last_error = RuntimeError(f"HTTP {resp.status_code}: {reason}")
            # 429 = rate limited (wait for the window to reset), 5xx = server side (back off).
            if resp.status_code == 429:
                delay = _rate_limit_delay(reason, attempt)
            else:
                delay = base_delay * 2 ** (attempt - 1)
        except (requests.ConnectionError, requests.Timeout) as exc:
            last_error = exc
            delay = base_delay * 2 ** (attempt - 1)
        log.warning("Open-Meteo request failed (attempt %d/%d): %s; retrying in %.0fs",
                    attempt, max_attempts, last_error, delay)
        if attempt < max_attempts:
            time.sleep(delay)
    raise DataUnavailableError(f"Open-Meteo request failed after {max_attempts} attempts: {last_error}")


def parse_hourly_response(payload: dict) -> tuple[pd.DataFrame, dict]:
    """Convert an Open-Meteo JSON payload into a UTC-indexed DataFrame and validate units.

    Returns the frame (columns = internal variable names) and the grid metadata.
    """
    if "hourly" not in payload or "time" not in payload["hourly"]:
        raise DataUnavailableError("Response has no 'hourly' block")
    if payload.get("utc_offset_seconds", 0) != 0:
        raise ValueError("Expected UTC timestamps (request timezone=GMT)")

    units = payload.get("hourly_units", {})
    hourly = payload["hourly"]
    frame = {}
    for api_name, values in hourly.items():
        if api_name == "time":
            continue
        if api_name not in VARIABLE_BY_API:
            continue
        var = VARIABLE_BY_API[api_name]
        if units.get(api_name) != var.unit:
            raise ValueError(f"Unexpected unit for {api_name}: {units.get(api_name)!r} (expected {var.unit!r})")
        frame[var.name] = pd.to_numeric(pd.Series(values, dtype="object"), errors="coerce").astype(float)

    index = pd.DatetimeIndex(pd.to_datetime(hourly["time"], format="%Y-%m-%dT%H:%M"), name="time_utc")
    df = pd.DataFrame(frame)
    df.index = index.tz_localize("UTC")
    if not df.index.is_monotonic_increasing or df.index.has_duplicates:
        raise ValueError("Timestamps are not strictly increasing")
    diffs = df.index.to_series().diff().dropna()
    if len(diffs) and not (diffs == pd.Timedelta(hours=1)).all():
        raise ValueError("Hourly timestamps are not regularly spaced")

    meta = {
        "grid_latitude": payload.get("latitude"),
        "grid_longitude": payload.get("longitude"),
        "elevation_m": payload.get("elevation"),
        "units": {VARIABLE_BY_API[k].name: v for k, v in units.items() if k in VARIABLE_BY_API},
    }
    return df, meta


def _chunk_ranges(start: date, end: date, chunk_years: int) -> list[tuple[date, date]]:
    ranges = []
    cur = start
    while cur <= end:
        nxt = date(min(cur.year + chunk_years, end.year + 1), 1, 1)
        chunk_end = min(nxt - timedelta(days=1), end)
        ranges.append((cur, chunk_end))
        cur = chunk_end + timedelta(days=1)
    return ranges


def download_hourly(location: Location, start_date: str, end_date: str | None = None,
                    product: str = "era5", chunk_years: int = 5, refresh_recent_days: int = 3,
                    force: bool = False) -> pd.DataFrame:
    """Download (or load from cache) hourly ERA5 data for a location.

    Data are cached per chunk in ``data/raw/<location>/``. Chunks whose end date lies in the past
    are immutable and never re-downloaded; the most recent chunk is refreshed when older than
    ``refresh_recent_days`` because ERA5T near-real-time data keep being appended.
    """
    dirs = location_dirs(location.key)
    today = datetime.now(timezone.utc).date()
    end = date.fromisoformat(end_date) if end_date else today
    # One day earlier so the first local-time day is complete after UTC->local conversion.
    start = date.fromisoformat(start_date) - timedelta(days=1)

    session = requests.Session()
    frames, metas = [], []
    for c_start, c_end in _chunk_ranges(start, end, chunk_years):
        stem = f"{product}_hourly_{c_start.isoformat()}_{c_end.isoformat()}"
        data_path = dirs["raw"] / f"{stem}.csv.gz"
        meta_path = dirs["raw"] / f"{stem}.json"
        is_recent = c_end >= today - timedelta(days=30)
        stale = False
        if data_path.exists() and meta_path.exists() and is_recent:
            downloaded = datetime.fromisoformat(json.loads(meta_path.read_text("utf-8"))["downloaded_utc"])
            stale = (datetime.now(timezone.utc) - downloaded) > timedelta(days=refresh_recent_days)
        if data_path.exists() and meta_path.exists() and not force and not stale:
            df = pd.read_csv(data_path, index_col=0, parse_dates=[0])
            df.index = pd.DatetimeIndex(df.index, name="time_utc")
            if df.index.tz is None:
                df.index = df.index.tz_localize("UTC")
            meta = json.loads(meta_path.read_text("utf-8"))
        else:
            params = {
                "latitude": location.latitude,
                "longitude": location.longitude,
                "start_date": c_start.isoformat(),
                "end_date": c_end.isoformat(),
                "hourly": ",".join(v.api_name for v in HOURLY_VARIABLES),
                "models": product,
                # Nearest grid cell that is land with a similar elevation (avoids sea cells for
                # coastal cities such as New York or London); this is also the API default.
                "cell_selection": "land",
                "timezone": "GMT",
                "wind_speed_unit": "kmh",
                "precipitation_unit": "mm",
                "temperature_unit": "celsius",
            }
            log.info("Downloading %s %s..%s", location.key, c_start, c_end)
            payload = _request_with_retry(params, session=session)
            df, meta = parse_hourly_response(payload)
            meta.update({"product": product, "request": params,
                         "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")})
            df.to_csv(data_path, float_format="%.4g")
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), "utf-8")
            time.sleep(1.0)  # be polite to the free API
        frames.append(df)
        metas.append(meta)

    hourly = pd.concat(frames).sort_index()
    hourly = hourly[~hourly.index.duplicated(keep="last")]
    grids = {(m["grid_latitude"], m["grid_longitude"]) for m in metas}
    if len(grids) != 1:
        raise ValueError(f"Inconsistent grid cells across chunks: {grids}")
    # Trailing rows without data (beyond ERA5T latency) are dropped; interior gaps are kept as NaN.
    valid = hourly.notna().all(axis=1)
    if not valid.any():
        raise DataUnavailableError("The API returned no valid observations")
    hourly = hourly.loc[: valid[valid].index[-1]]
    hourly.attrs.update(metas[-1])
    return hourly


def save_grid_metadata(location: Location, hourly: pd.DataFrame) -> Path:
    dirs = location_dirs(location.key)
    path = dirs["processed"] / "source_metadata.json"
    meta = {
        "location": location.display,
        "requested_latitude": location.latitude,
        "requested_longitude": location.longitude,
        "grid_latitude": hourly.attrs.get("grid_latitude"),
        "grid_longitude": hourly.attrs.get("grid_longitude"),
        "grid_elevation_m": hourly.attrs.get("elevation_m"),
        "product": hourly.attrs.get("product", "era5"),
        "api": ARCHIVE_URL,
        "first_hour_utc": hourly.index[0].isoformat(),
        "last_valid_hour_utc": hourly.index[-1].isoformat(),
        "units": hourly.attrs.get("units"),
        "variables": [{"api_name": v.api_name, "name": v.name, "unit": v.unit,
                       "semantics": "preceding-hour accumulation/mean" if v.accumulated else "instantaneous"}
                      for v in HOURLY_VARIABLES],
    }
    path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), "utf-8")
    return path
