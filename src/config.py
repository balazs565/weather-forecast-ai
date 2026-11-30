"""Central configuration: project paths, locations and experiment settings."""
from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = PROJECT_ROOT / "config"
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
RESULTS_DIR = REPORTS_DIR / "results"
ACADEMIC_DIR = REPORTS_DIR / "academic"

TARGETS = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]

TARGET_META = {
    "temp_mean": {"label": "Average temperature", "label_hu": "Átlaghőmérséklet", "unit": "°C",
                  "agg": "mean", "short": "Temperature"},
    "precip_total": {"label": "Total precipitation", "label_hu": "Csapadékösszeg", "unit": "mm",
                     "agg": "sum", "short": "Precipitation"},
    "wind_mean": {"label": "Average wind speed", "label_hu": "Átlagos szélsebesség", "unit": "km/h",
                  "agg": "mean", "short": "Wind speed"},
    "sunshine_total": {"label": "Total sunshine duration", "label_hu": "Napfénytartam", "unit": "h",
                       "agg": "sum", "short": "Sunshine"},
    "rh_mean": {"label": "Relative humidity", "label_hu": "Relatív páratartalom", "unit": "%",
                "agg": "mean", "short": "Humidity"},
    "pressure_mean": {"label": "Surface pressure", "label_hu": "Felszíni légnyomás", "unit": "hPa",
                      "agg": "mean", "short": "Pressure"},
    "cloud_mean": {"label": "Cloud cover", "label_hu": "Felhőborítottság", "unit": "%",
                   "agg": "mean", "short": "Cloud cover"},
    "radiation_mean": {"label": "Shortwave radiation", "label_hu": "Rövidhullámú sugárzás", "unit": "W/m²",
                       "agg": "mean", "short": "Radiation"},
}

MODEL_META = {
    "clim_all": {"label": "Climatology (all years)", "label_hu": "Klimatológia (összes év)", "family": "baseline"},
    "clim_30": {"label": "Climatology (last 30 years)", "label_hu": "Klimatológia (utolsó 30 év)", "family": "baseline"},
    "trend_30": {"label": "30-year linear trend", "label_hu": "30 éves lineáris trend", "family": "baseline"},
    "xgboost": {"label": "XGBoost", "label_hu": "XGBoost", "family": "ml"},
    "lstm": {"label": "LSTM", "label_hu": "LSTM", "family": "ml"},
}


@dataclass(frozen=True)
class Location:
    key: str
    name: str
    country: str
    latitude: float
    longitude: float
    timezone: str
    enabled: bool = True
    name_hu: str = ""

    @property
    def display(self) -> str:
        return f"{self.name}, {self.country}"

    @property
    def display_hu(self) -> str:
        return self.name_hu or self.name


@lru_cache(maxsize=1)
def load_experiment_config() -> dict:
    with open(CONFIG_DIR / "experiment.json", encoding="utf-8") as fh:
        return json.load(fh)


@lru_cache(maxsize=1)
def load_locations() -> dict[str, Location]:
    with open(CONFIG_DIR / "locations.json", encoding="utf-8") as fh:
        raw = json.load(fh)
    return {key: Location(key=key, **val) for key, val in raw.items()}


def get_location(key: str) -> Location:
    locations = load_locations()
    if key not in locations:
        raise KeyError(f"Unknown location '{key}'. Known: {', '.join(locations)}")
    return locations[key]


def location_dirs(key: str) -> dict[str, Path]:
    """All per-location directories (created on demand)."""
    dirs = {
        "raw": RAW_DIR / key,
        "processed": PROCESSED_DIR / key,
        "models": ARTIFACTS_DIR / key / "models",
        "scalers": ARTIFACTS_DIR / key / "scalers",
        "artifacts": ARTIFACTS_DIR / key,
        "results": RESULTS_DIR / key,
        "figures": FIGURES_DIR / key,
    }
    for path in dirs.values():
        path.mkdir(parents=True, exist_ok=True)
    return dirs
