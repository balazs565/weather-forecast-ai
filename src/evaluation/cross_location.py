"""Cross-location comparison of backtest results.

Each location has its own models, tuned and tested independently with the same protocol, so the
comparison shows whether the conclusions for one city hold in other climates. No model is
transferred between locations.
"""
from __future__ import annotations

import json
import logging

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from src.config import (ACADEMIC_DIR, ARTIFACTS_DIR, FIGURES_DIR, PROCESSED_DIR, RESULTS_DIR,  # noqa: E402
                        load_locations)

log = logging.getLogger(__name__)
TARGETS = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]
SUMMARY_CSV = RESULTS_DIR / "cross_location_summary.csv"


def trained_locations() -> list[str]:
    return [k for k in load_locations() if (ARTIFACTS_DIR / k / "manifest.json").exists()
            and (RESULTS_DIR / k / "skill_bootstrap.csv").exists()]


def build_summary() -> pd.DataFrame:
    locs = load_locations()
    rows = []
    for key in trained_locations():
        res = RESULTS_DIR / key
        overall = pd.read_csv(res / "metrics_overall.csv")
        boot = pd.read_csv(res / "skill_bootstrap.csv")
        if "reference" not in boot:
            boot["reference"] = "clim_30"
        boot = boot[boot.horizon_band == "all"]
        stats_path = res / "descriptive_stats.json"
        stats = json.loads(stats_path.read_text("utf-8")) if stats_path.exists() else {}
        src_path = PROCESSED_DIR / key / "source_metadata.json"
        src = json.loads(src_path.read_text("utf-8")) if src_path.exists() else {}
        for var in TARGETS:
            ref = overall[(overall.variable == var) & (overall.model == "clim_30")].iloc[0]
            row = {"location": key, "name": locs[key].name, "name_hu": locs[key].display_hu,
                   "grid_lat": src.get("grid_latitude"), "grid_lon": src.get("grid_longitude"),
                   "elevation_m": src.get("grid_elevation_m"),
                   "temp_trend_per_decade": stats.get("temp_trend_per_decade"),
                   "variable": var, "n": int(ref["n"]), "clim30_MAE": ref["MAE"], "clim30_bias": ref["bias"]}
            for model in ("xgboost", "lstm", "trend_30", "clim_all"):
                b = boot[(boot.variable == var) & (boot.model == model) & (boot.reference == "clim_30")]
                if len(b):
                    row[f"{model}_skill"] = b.skill.iloc[0]
                    row[f"{model}_ci_low"] = b.ci_low.iloc[0]
                    row[f"{model}_ci_high"] = b.ci_high.iloc[0]
                o = overall[(overall.variable == var) & (overall.model == model)]
                if len(o):
                    row[f"{model}_coverage"] = o.coverage.iloc[0]
            for model in ("xgboost", "lstm"):
                b = boot[(boot.variable == var) & (boot.model == model) & (boot.reference == "trend_30")]
                if len(b):
                    row[f"{model}_vs_trend"] = b.skill.iloc[0]
                    row[f"{model}_vs_trend_ci_low"] = b.ci_low.iloc[0]
                    row[f"{model}_vs_trend_ci_high"] = b.ci_high.iloc[0]
            rows.append(row)
    return pd.DataFrame(rows)


def _coord_hu(lat, lon) -> str:
    """Hungarian hemisphere letters: É/D (north/south), K/Ny (east/west), decimal comma."""
    if lat is None or lon is None or pd.isna(lat) or pd.isna(lon):
        return "–"
    lat_s = f"{abs(lat):.2f}° {'É' if lat >= 0 else 'D'}"
    lon_s = f"{abs(lon):.2f}° {'K' if lon >= 0 else 'Ny'}"
    return f"{lat_s}, {lon_s}".replace(".", ",")


def _pct(v, lo=None, hi=None, digits=1) -> str:
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "–"
    s = f"{v * 100:+.{digits}f}%" if round(v * 100, digits) != 0 else f"{0:.{digits}f}%"
    if lo is not None and not np.isnan(lo):
        s += f" [{lo * 100:+.{digits}f}; {hi * 100:+.{digits}f}]"
        if lo > 0:
            s = f"**{s}**"
        elif hi < 0:
            s = f"*{s}* ↓"
    return s.replace(".", ",")


def write_markdown(df: pd.DataFrame) -> None:
    from src.visualization.style import VAR_LABEL_HU
    parts = ["# Helyszínek összehasonlítása (automatikusan generálva)\n",
             "Minden helyszín saját, külön hangolt és tesztelt modelleket kapott, azonos protokollal "
             "(fejlesztés: tanítás 1999-ig, validáció 2000–2009; teszt: gördülő backtest, célhónapok "
             "2010-01-től). Skill = 1 − MAE(modell)/MAE(Klim-30), az 1–18 hónapos horizontokon együtt; "
             "szögletes zárójelben a célévekre vett blokk-bootstrap 95%-os intervalluma. **Félkövér** = "
             "szignifikánsan jobb (az intervallum alsó határa > 0); *dőlt* ↓ = szignifikánsan rosszabb "
             "(az intervallum felső határa < 0).\n"]
    meta = df.drop_duplicates("location")
    parts.append("\n## Helyszínek\n")
    parts.append("| Helyszín | ERA5-rácspont | Magasság (m) | Éves középhőmérséklet trendje (°C/évtized, 1950–2025) |")
    parts.append("|---|---|---|---|")
    for _, r in meta.iterrows():
        trend = "–" if r.temp_trend_per_decade is None or pd.isna(r.temp_trend_per_decade) \
            else f"{r.temp_trend_per_decade:+.2f}".replace(".", ",")
        elev = "–" if r.elevation_m is None or pd.isna(r.elevation_m) else f"{r.elevation_m:.0f}"
        parts.append(f"| {r.name_hu} | {_coord_hu(r.grid_lat, r.grid_lon)} | {elev} | {trend} |")
    for var in TARGETS:
        label, unit = VAR_LABEL_HU[var]
        sub = df[df.variable == var]
        parts.append(f"\n## {label} ({unit})\n")
        parts.append("| Helyszín | Klim-30 MAE | Klim-30 torzítás | XGBoost | LSTM | Trend-30 | "
                     "Legjobb ML a Trend-30-hoz képest |")
        parts.append("|---|---|---|---|---|---|---|")
        for _, r in sub.iterrows():
            best = "xgboost" if r.get("xgboost_vs_trend", -9) >= r.get("lstm_vs_trend", -9) else "lstm"
            vs = _pct(r.get(f"{best}_vs_trend"), r.get(f"{best}_vs_trend_ci_low"), r.get(f"{best}_vs_trend_ci_high"))
            parts.append(
                f"| {r.name_hu} | {r.clim30_MAE:.2f} | {r.clim30_bias:+.2f} | ".replace(".", ",")
                + f"{_pct(r.get('xgboost_skill'), r.get('xgboost_ci_low'), r.get('xgboost_ci_high'))} | "
                + f"{_pct(r.get('lstm_skill'), r.get('lstm_ci_low'), r.get('lstm_ci_high'))} | "
                + f"{_pct(r.get('trend_30_skill'), r.get('trend_30_ci_low'), r.get('trend_30_ci_high'))} | "
                + f"{'XGBoost' if best == 'xgboost' else 'LSTM'}: {vs} |")
    parts.append("\n## 80%-os előrejelzési intervallumok empirikus lefedettsége (összes horizont)\n")
    parts.append("| Helyszín | " + " | ".join(VAR_LABEL_HU[v][0] for v in TARGETS) + " |")
    parts.append("|---|" + "---|" * len(TARGETS))
    for key in df.location.unique():
        sub = df[df.location == key].set_index("variable")
        cells = []
        for v in TARGETS:
            covs = [sub.loc[v].get(f"{m}_coverage") for m in ("xgboost", "lstm")]
            covs = [c for c in covs if c is not None and not pd.isna(c)]
            if not covs:
                cells.append("–")
            elif round(min(covs) * 100) == round(max(covs) * 100):
                cells.append(f"{min(covs) * 100:.0f}%")
            else:
                cells.append(f"{min(covs) * 100:.0f}–{max(covs) * 100:.0f}%")
        parts.append(f"| {sub.name_hu.iloc[0]} | " + " | ".join(cells) + " |")
    (ACADEMIC_DIR / "helyszinek_osszehasonlitasa.md").write_text("\n".join(parts) + "\n", "utf-8")


def make_figure(df: pd.DataFrame) -> None:
    from src.visualization.figures import _hu, _setup
    from src.visualization.style import COLORS_LIGHT, INK_LIGHT, MARKERS, MODEL_LABEL_HU, VAR_LABEL_HU
    _setup()
    models = ["trend_30", "xgboost", "lstm"]
    locs = list(dict.fromkeys(df.location))
    names = df.drop_duplicates("location").set_index("location").name_hu
    fig, axes = plt.subplots(1, 4, figsize=(9.6, 0.55 * len(locs) + 1.9), sharey=True)
    for ax, var in zip(axes, TARGETS):
        sub = df[df.variable == var].set_index("location")
        for k, m in enumerate(models):
            y = np.arange(len(locs)) + (k - 1) * 0.22
            x = sub.loc[locs, f"{m}_skill"].to_numpy() * 100
            lo = sub.loc[locs, f"{m}_ci_low"].to_numpy() * 100
            hi = sub.loc[locs, f"{m}_ci_high"].to_numpy() * 100
            ax.errorbar(x, y, xerr=[x - lo, hi - x], fmt=MARKERS[m], ms=4.5, color=COLORS_LIGHT[m],
                        elinewidth=1.2, capsize=0, label=MODEL_LABEL_HU[m])
        ax.axvline(0, color=INK_LIGHT["primary"], lw=0.9)
        ax.set_title(VAR_LABEL_HU[var][0].replace("Havi ", "").capitalize(), loc="left")
        ax.set_xlabel("Skill a Klim-30-hoz (%)")
        ax.grid(axis="y", visible=False)
        _hu(ax, "x")
    axes[0].set_yticks(range(len(locs)), [names[k] for k in locs])
    axes[0].invert_yaxis()
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.08))
    fig.suptitle("A 30 éves klimatológiához viszonyított skill helyszínenként, 2010–2026 (95%-os blokk-bootstrap intervallum)",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    path = FIGURES_DIR / "helyszinek_skill_osszehasonlitas.png"
    fig.savefig(path)
    plt.close(fig)
    log.info("Figure %s", path.name)


def run_cross_location_summary() -> pd.DataFrame:
    df = build_summary()
    if df.empty:
        raise RuntimeError("No trained locations with backtest results found.")
    df.to_csv(SUMMARY_CSV, index=False, float_format="%.5g")
    write_markdown(df)
    make_figure(df)
    log.info("Cross-location summary for %d locations", df.location.nunique())
    return df
