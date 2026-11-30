"""Publication-quality figures (Matplotlib, Hungarian labels, 300 dpi PNG) and result tables.

Every figure is drawn from files produced by the pipeline (monthly dataset, backtest
predictions, metrics CSVs, production forecast); nothing is typed in by hand.
"""
from __future__ import annotations

import json
import logging

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import FuncFormatter, MaxNLocator  # noqa: E402

from src.config import ACADEMIC_DIR, get_location, location_dirs, load_experiment_config  # noqa: E402
from src.preprocessing.dataset import load_monthly  # noqa: E402
from src.visualization.style import (COLORS_LIGHT, INK_LIGHT, MARKERS, MODEL_LABEL_HU,  # noqa: E402
                                     MODEL_ORDER, MONTHS_HU, VAR_LABEL_HU)

log = logging.getLogger(__name__)
INK = INK_LIGHT
TARGETS = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]


def _setup() -> None:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Arial"],
        "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9, "legend.fontsize": 8,
        "axes.edgecolor": INK["axis"], "axes.labelcolor": INK["secondary"], "axes.titlecolor": INK["primary"],
        "xtick.color": INK["muted"], "ytick.color": INK["muted"], "text.color": INK["primary"],
        "axes.grid": True, "grid.color": INK["grid"], "grid.linewidth": 0.6, "grid.linestyle": "-",
        "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True,
        "lines.linewidth": 1.6, "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
        "legend.frameon": False, "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight",
        "figure.facecolor": "white", "axes.facecolor": "white",
    })


def _hu(ax, axis: str = "y") -> None:
    """Hungarian decimal comma on numeric tick labels."""
    fmt = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
    if "y" in axis:
        ax.yaxis.set_major_formatter(fmt)
    if "x" in axis:
        ax.xaxis.set_major_formatter(fmt)


def _num(v: float, d: int = 2) -> str:
    return f"{v:.{d}f}".replace(".", ",")


def _save(fig, path) -> None:
    fig.savefig(path)
    plt.close(fig)
    log.info("Figure %s", path.name)


def _annual(monthly: pd.DataFrame, var: str, how: str) -> pd.Series:
    s = monthly[var]
    counts = s.groupby(s.index.year).count()
    full_years = counts[counts == 12].index
    g = s.groupby(s.index.year)
    out = g.mean() if how == "mean" else g.sum()
    return out.loc[full_years]


def _trend(x: np.ndarray, y: np.ndarray) -> tuple[float, float, np.ndarray]:
    b, a = np.polyfit(x, y, 1)
    return a, b, a + b * x


# ------------------------------------------------------------------ data figures
def fig_temperature_trend(monthly, out, place: str):
    ann = _annual(monthly, "temp_mean", "mean")
    x, y = ann.index.to_numpy(float), ann.to_numpy()
    _, b, fit = _trend(x, y)
    roll = ann.rolling(11, center=True, min_periods=6).mean()
    fig, ax = plt.subplots(figsize=(7.0, 3.4))
    ax.plot(x, y, color=INK["muted"], lw=1.0, marker="o", ms=3, label="Éves középhőmérséklet")
    ax.plot(roll.index, roll.values, color=COLORS_LIGHT["clim_30"], lw=2.2, label="11 éves mozgóátlag")
    ax.plot(x, fit, color=COLORS_LIGHT["xgboost"], lw=1.6, ls="--",
            label=f"Lineáris trend: {_num(b * 10)} °C / évtized")
    ax.set_ylabel("°C")
    ax.set_title(f"Éves középhőmérséklet, {place} (ERA5), {int(x[0])}–{int(x[-1])}", loc="left")
    ax.legend(loc="upper left")
    _hu(ax)
    _save(fig, out / "01_eves_homerseklet_trend.png")
    return {"temp_trend_per_decade": float(b * 10), "years": [int(x[0]), int(x[-1])]}


def fig_seasonal_cycle(monthly, out):
    periods = {"1961–1990": (1961, 1990), "1991–2020": (1991, 2020)}
    colors = {"1961–1990": COLORS_LIGHT["clim_30"], "1991–2020": COLORS_LIGHT["xgboost"]}
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2), sharex=True)
    months = np.arange(1, 13)
    rows = []
    for ax, var in zip(axes.flat, TARGETS):
        label, unit = VAR_LABEL_HU[var]
        for name, (a, b) in periods.items():
            sub = monthly.loc[(monthly.index.year >= a) & (monthly.index.year <= b), var]
            g = sub.groupby(sub.index.month)
            mean, q25, q75 = g.mean(), g.quantile(0.25), g.quantile(0.75)
            ax.fill_between(months, q25, q75, color=colors[name], alpha=0.12, lw=0)
            ax.plot(months, mean, color=colors[name], marker="o" if name.startswith("1961") else "s", ms=4,
                    label=f"{name} átlag")
            for m in months:
                rows.append({"variable": var, "period": name, "month": m, "mean": mean[m], "q25": q25[m], "q75": q75[m]})
        ax.set_title(label, loc="left")
        ax.set_ylabel(unit)
        ax.set_xticks(months, MONTHS_HU, rotation=45, fontsize=7)
        _hu(ax)
    axes[0, 0].legend(loc="upper left")
    fig.suptitle("Évszakos menet két 30 éves normálperiódusban (sáv: interkvartilis terjedelem)",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "02_evszakos_menet_normalperiodusok.png")
    return pd.DataFrame(rows)


def fig_precip_variability(monthly, out):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.3), gridspec_kw={"width_ratios": [1.1, 1]})
    data = [monthly.loc[monthly.index.month == m, "precip_total"].dropna().to_numpy() for m in range(1, 13)]
    bp = ax1.boxplot(data, widths=0.5, patch_artist=True, showfliers=True,
                     medianprops={"color": INK["primary"], "lw": 1.2},
                     flierprops={"marker": "o", "ms": 2.5, "mfc": INK["muted"], "mec": "none"},
                     whiskerprops={"color": INK["muted"]}, capprops={"color": INK["muted"]})
    for patch in bp["boxes"]:
        patch.set(facecolor=COLORS_LIGHT["clim_30"] + "33", edgecolor=COLORS_LIGHT["clim_30"])
    ax1.set_xticks(range(1, 13), MONTHS_HU, rotation=45, fontsize=7)
    ax1.set_ylabel("mm")
    ax1.set_title("Havi csapadékösszegek eloszlása", loc="left")
    ann = _annual(monthly, "precip_total", "sum")
    ax2.bar(ann.index, ann.values, width=0.7, color=COLORS_LIGHT["clim_30"], alpha=0.85)
    ax2.axhline(ann.mean(), color=INK["primary"], lw=1, ls="--")
    ax2.text(ann.index[0], ann.mean() * 1.02, f"átlag {ann.mean():.0f} mm", fontsize=7, color=INK["secondary"])
    ax2.set_ylabel("mm / év")
    ax2.set_title("Éves csapadékösszeg", loc="left")
    cv = ann.std() / ann.mean()
    ax2.text(0.99, 0.97, f"variációs együttható: {_num(cv * 100, 1)}%", transform=ax2.transAxes,
             ha="right", va="top", fontsize=7, color=INK["secondary"])
    for a in (ax1, ax2):
        _hu(a)
    fig.tight_layout()
    _save(fig, out / "03_csapadek_variabilitas.png")
    return {"annual_precip_mean": float(ann.mean()), "annual_precip_cv": float(cv)}


def fig_wind_sun_trends(monthly, out):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.0))
    stats = {}
    for ax, (var, how, title, unit) in zip(axes, [("wind_mean", "mean", "Éves átlagos szélsebesség", "km/h"),
                                                  ("sunshine_total", "sum", "Éves napfénytartam (ERA5-ből számított)", "óra")]):
        ann = _annual(monthly, var, how)
        x, y = ann.index.to_numpy(float), ann.to_numpy()
        _, b, fit = _trend(x, y)
        ax.plot(x, y, color=INK["muted"], lw=1, marker="o", ms=2.5)
        ax.plot(x, fit, color=COLORS_LIGHT["xgboost"], ls="--", lw=1.5, label=f"trend: {_num(b * 10, 2)} {unit} / évtized")
        ax.set_title(title, loc="left")
        ax.set_ylabel(unit)
        ax.legend(loc="best")
        _hu(ax)
        stats[f"{var}_trend_per_decade"] = float(b * 10)
    fig.tight_layout()
    _save(fig, out / "04_szel_napfeny_trend.png")
    return stats


# ------------------------------------------------------------- evaluation figures
def _models_present(df):
    return [m for m in MODEL_ORDER if m in set(df["model"])]


def fig_metric_by_horizon(by_h, out, metric: str, fname: str, title: str, ref_line: float | None = None):
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.4), sharex=True)
    for ax, var in zip(axes.flat, TARGETS):
        label, unit = VAR_LABEL_HU[var]
        sub = by_h[by_h.variable == var]
        for m in _models_present(sub):
            s = sub[sub.model == m].sort_values("horizon")
            vals = s[metric] * (100 if "skill" in metric else 1)
            ax.plot(s.horizon, vals, color=COLORS_LIGHT[m], marker=MARKERS[m], ms=3.5, lw=1.5, label=MODEL_LABEL_HU[m])
        if ref_line is not None:
            ax.axhline(ref_line, color=INK["primary"], lw=0.9)
        ax.set_title(label, loc="left")
        ax.set_ylabel("%" if "skill" in metric else unit)
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        _hu(ax)
    for ax in axes[1]:
        ax.set_xlabel("Előrejelzési horizont (hónap)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.06))
    fig.suptitle(title, x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / fname)


def fig_scatter(bt, out, horizons=(1, 12)):
    models = [m for m in ("clim_30", "xgboost", "lstm") if m in set(bt.model)]
    fig, axes = plt.subplots(len(horizons), 4, figsize=(8.2, 4.4))
    for r, h in enumerate(horizons):
        for c, var in enumerate(TARGETS):
            ax = axes[r, c]
            sub = bt[(bt.variable == var) & (bt.horizon == h)]
            lo = np.nanmin([sub.obs.min(), sub.pred.min()])
            hi = np.nanmax([sub.obs.max(), sub.pred.max()])
            for m in models:
                s = sub[sub.model == m]
                ax.scatter(s.obs, s.pred, s=7, color=COLORS_LIGHT[m], marker=MARKERS[m], alpha=0.55,
                           lw=0, label=MODEL_LABEL_HU[m])
            ax.plot([lo, hi], [lo, hi], color=INK["primary"], lw=0.8)
            ax.set_xlim(lo, hi)
            ax.set_ylim(lo, hi)
            if r == 0:
                ax.set_title(f"{VAR_LABEL_HU[var][0].replace('Havi ', '')} ({VAR_LABEL_HU[var][1]})", loc="left", fontsize=8)
            if c == 0:
                ax.set_ylabel(f"h = {h} hó\nelőrejelzett")
            if r == len(horizons) - 1:
                ax.set_xlabel("megfigyelt")
            ax.tick_params(labelsize=6.5)
            _hu(ax, "xy")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.05), markerscale=2)
    fig.suptitle("Megfigyelt és előrejelzett havi értékek a tesztidőszakban (2010–2026)", x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "07_megfigyelt_vs_elorejelzett.png")


def fig_timeseries(bt, out, h=12, model="xgboost"):
    fig, axes = plt.subplots(4, 1, figsize=(7.6, 8.0), sharex=True)
    for ax, var in zip(axes, TARGETS):
        label, unit = VAR_LABEL_HU[var]
        sub = bt[(bt.variable == var) & (bt.horizon == h)].copy()
        sub["t"] = pd.PeriodIndex(sub.target_month, freq="M").to_timestamp()
        obs = sub[sub.model == "clim_30"].sort_values("t")
        mm = sub[sub.model == model].sort_values("t")
        cl = sub[sub.model == "clim_30"].sort_values("t")
        ax.fill_between(mm.t, mm.lo, mm.hi, color=COLORS_LIGHT[model], alpha=0.15, lw=0, label=f"{MODEL_LABEL_HU[model]} 80%-os intervallum")
        ax.plot(cl.t, cl.pred, color=COLORS_LIGHT["clim_30"], lw=1.2, label=MODEL_LABEL_HU["clim_30"])
        ax.plot(mm.t, mm.pred, color=COLORS_LIGHT[model], lw=1.4, label=MODEL_LABEL_HU[model])
        ax.plot(obs.t, obs.obs, color=INK["primary"], lw=0.9, marker="o", ms=1.8, label="Megfigyelt (ERA5)")
        ax.set_title(label, loc="left")
        ax.set_ylabel(unit)
        _hu(ax)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.04))
    fig.suptitle(f"{h} hónapos előrejelzések és megfigyelések a tesztidőszakban", x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / f"08_idosor_h{h}_{model}.png")


def fig_forecast_fan(monthly, fc, out, model="xgboost"):
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.4))
    issue = pd.Period(fc.issue_month.iloc[0], freq="M")
    for ax, var in zip(axes.flat, TARGETS):
        label, unit = VAR_LABEL_HU[var]
        hist = monthly[var].loc[issue - 35: issue]
        ht = hist.index.to_timestamp()
        ax.plot(ht, hist.values, color=INK["primary"], lw=1.2, marker="o", ms=2, label="Megfigyelt (ERA5)")
        for m in ("clim_30", model):
            s = fc[(fc.variable == var) & (fc.model == m)].sort_values("horizon")
            t = pd.PeriodIndex(s.target_month, freq="M").to_timestamp()
            if m == model:
                ax.fill_between(t, s.lo, s.hi, color=COLORS_LIGHT[m], alpha=0.15, lw=0, label="80%-os előrejelzési intervallum")
            ax.plot(t, s.pred, color=COLORS_LIGHT[m], marker=MARKERS[m], ms=2.5, lw=1.4, label=MODEL_LABEL_HU[m])
        ax.axvline(issue.to_timestamp(how="end"), color=INK["muted"], lw=0.8)
        ax.set_title(label, loc="left")
        ax.set_ylabel(unit)
        ax.tick_params(axis="x", labelsize=7, rotation=30)
        _hu(ax)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.06))
    fig.suptitle(f"Becslések {issue.strftime('%Y-%m')} kiadási hónaptól 18 hónapra (függőleges vonal: utolsó megfigyelés)",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "10_elorejelzes_18_honap.png")


def fig_importance(res_dir, out, var="temp_mean", top=15):
    p = res_dir / f"xgb_importance_{var}.csv"
    if not p.exists():
        return
    imp = pd.read_csv(p, index_col=0).iloc[:top, 0][::-1]
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.barh(range(len(imp)), imp.values / imp.values.sum() * 100, height=0.6, color=COLORS_LIGHT["xgboost"])
    ax.set_yticks(range(len(imp)), [s.replace("__", " · ") for s in imp.index], fontsize=7)
    ax.set_xlabel("Relatív információnyereség (gain), % a top 15-ön belül")
    ax.set_title(f"XGBoost – legfontosabb jellemzők ({VAR_LABEL_HU[var][0].lower()})", loc="left")
    ax.grid(axis="y", visible=False)
    _hu(ax, "x")
    _save(fig, out / f"11_xgb_jellemzo_fontossag_{var}.png")


# ------------------------------------------------------------------------ tables
def _md_table(df: pd.DataFrame, floatfmt: dict | None = None) -> str:
    floatfmt = floatfmt or {}
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (float, np.floating)):
                cells.append("–" if np.isnan(v) else f"{v:.{floatfmt.get(c, 2)}f}".replace(".", ","))
            else:
                cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def tables_path(location_key: str):
    return ACADEMIC_DIR / f"eredmenyek_tablazatok_{location_key}.md"


def write_tables(res_dir, extra: dict, location_key: str, place: str) -> None:
    cfg = load_experiment_config()
    by_h = pd.read_csv(res_dir / "metrics_by_horizon.csv")
    overall = pd.read_csv(res_dir / "metrics_overall.csv")
    boot_all = pd.read_csv(res_dir / "skill_bootstrap.csv")
    if "reference" not in boot_all:
        boot_all["reference"] = "clim_30"
    boot = boot_all[boot_all.reference == "clim_30"]
    boot_trend = boot_all[boot_all.reference == "trend_30"]
    parts = [f"# Eredménytáblák – {place} (automatikusan generálva a backtest kimenetéből)\n",
             "Tesztidőszak: célhónapok 2010-01-től a legutolsó teljes hónapig; gördülő kiindulópontú (évente "
             "újratanított) backtest. MAE = átlagos abszolút hiba, RMSE = négyzetes középhiba, Bias = átlagos "
             "(előrejelzett − megfigyelt) eltérés, Skill = 1 − MAE/MAE(Klim-30), Lefedettség = a megfigyelés az "
             "80%-os intervallumba esett-e.\n"]
    for var in TARGETS:
        label, unit = VAR_LABEL_HU[var]
        sub = by_h[(by_h.variable == var) & (by_h.horizon.isin(cfg["horizons"]["evaluation"]))].copy()
        sub["Modell"] = sub.model.map(MODEL_LABEL_HU)
        sub["order"] = sub.model.map({m: i for i, m in enumerate(MODEL_ORDER)})
        sub = sub.sort_values(["horizon", "order"])
        sub["Skill_%"] = sub["MAE_skill"] * 100
        sub["Lefedettség_%"] = sub["coverage"] * 100
        t = sub[["horizon", "Modell", "n", "MAE", "RMSE", "bias", "Skill_%", "Lefedettség_%"]].rename(
            columns={"horizon": "Horizont (hó)", "bias": "Bias"})
        parts.append(f"\n## {label} ({unit})\n")
        parts.append(_md_table(t, {"Skill_%": 1, "Lefedettség_%": 1}))
    parts.append("\n\n## Összesített eredmények (minden horizont, 1–18 hónap)\n")
    o = overall.copy()
    o["Változó"] = o.variable.map(lambda v: VAR_LABEL_HU[v][0])
    o["Modell"] = o.model.map(MODEL_LABEL_HU)
    o["order"] = o.model.map({m: i for i, m in enumerate(MODEL_ORDER)})
    o = o.sort_values(["variable", "order"])
    o["Skill_%"] = o["MAE_skill"] * 100
    o["Lefedettség_%"] = o["coverage"] * 100
    parts.append(_md_table(o[["Változó", "Modell", "n", "MAE", "RMSE", "bias", "Skill_%", "Lefedettség_%", "mean_width"]]
                           .rename(columns={"bias": "Bias", "mean_width": "Átl. intervallumszélesség"}),
                           {"Skill_%": 1, "Lefedettség_%": 1}))
    parts.append("\n\n## A Klim-30-hoz viszonyított skill blokk-bootstrap 95%-os konfidenciaintervalluma\n")
    parts.append("Blokk = célév (a célévek újramintavételezése, 2000 ismétlés). p(nem jobb) = azon bootstrap-minták "
                 "aránya, amelyekben a modell MAE-je nem kisebb a Klim-30-énál.\n")
    b = boot[boot.horizon_band.isin(["1", "2-3", "4-6", "7-12", "13-18", "all"])].copy()
    b["Változó"] = b.variable.map(lambda v: VAR_LABEL_HU[v][0])
    b["Modell"] = b.model.map(MODEL_LABEL_HU)
    for c in ("skill", "ci_low", "ci_high"):
        b[c] = b[c] * 100
    parts.append(_md_table(b[["Változó", "horizon_band", "Modell", "skill", "ci_low", "ci_high", "p_not_better", "n_years"]]
                           .rename(columns={"horizon_band": "Horizontsáv", "skill": "Skill_%", "ci_low": "CI alsó_%",
                                            "ci_high": "CI felső_%", "p_not_better": "p(nem jobb)", "n_years": "Célévek"}),
                           {"Skill_%": 1, "CI alsó_%": 1, "CI felső_%": 1, "p(nem jobb)": 3}))
    if len(boot_trend):
        parts.append("\n\n## A gépi tanulási modellek skillje a 30 éves lineáris trendhez (Trend-30) viszonyítva\n")
        parts.append("Szigorúbb összehasonlítás: Skill = 1 − MAE(modell)/MAE(Trend-30), azonos blokk-bootstrap eljárással.\n")
        t = boot_trend[boot_trend.horizon_band.isin(["1", "4-6", "7-12", "13-18", "all"])].copy()
        t["Változó"] = t.variable.map(lambda v: VAR_LABEL_HU[v][0])
        t["Modell"] = t.model.map(MODEL_LABEL_HU)
        for c in ("skill", "ci_low", "ci_high"):
            t[c] = t[c] * 100
        parts.append(_md_table(t[["Változó", "horizon_band", "Modell", "skill", "ci_low", "ci_high", "p_not_better"]]
                               .rename(columns={"horizon_band": "Horizontsáv", "skill": "Skill_%", "ci_low": "CI alsó_%",
                                                "ci_high": "CI felső_%", "p_not_better": "p(nem jobb)"}),
                               {"Skill_%": 1, "CI alsó_%": 1, "CI felső_%": 1, "p(nem jobb)": 3}))
    parts.append("\n\n## Leíró statisztikák\n")
    parts.append("```json\n" + json.dumps(extra, indent=2, ensure_ascii=False) + "\n```\n")
    tables_path(location_key).write_text("\n".join(parts), "utf-8")


def make_all_figures(location_key: str) -> None:
    _setup()
    dirs = location_dirs(location_key)
    out, res = dirs["figures"], dirs["results"]
    place = get_location(location_key).display_hu
    monthly = load_monthly(location_key)
    monthly.index = pd.PeriodIndex(monthly.index, freq="M")
    ts = monthly.copy()
    ts.index = ts.index.to_timestamp()
    extra = {}
    extra.update(fig_temperature_trend(ts, out, place))
    seasonal = fig_seasonal_cycle(ts, out)
    seasonal.to_csv(res / "seasonal_normals_1961_1990_vs_1991_2020.csv", index=False, float_format="%.4g")
    extra.update(fig_precip_variability(ts, out))
    extra.update(fig_wind_sun_trends(ts, out))

    bt = pd.read_csv(res / "backtest_predictions.csv")
    by_h = pd.read_csv(res / "metrics_by_horizon.csv")
    fig_metric_by_horizon(by_h, out, "MAE", "05_mae_horizont_szerint.png",
                          "Átlagos abszolút hiba (MAE) az előrejelzési horizont függvényében – tesztidőszak")
    fig_metric_by_horizon(by_h, out, "MAE_skill", "06_skill_horizont_szerint.png",
                          "MAE-skill a 30 éves klimatológiához képest (0 = nincs javulás; pozitív = jobb)", ref_line=0.0)
    fig_metric_by_horizon(by_h, out, "coverage", "09_intervallum_lefedettseg.png",
                          "Az 80%-os előrejelzési intervallumok empirikus lefedettsége (vonal: névleges 0,8)",
                          ref_line=load_experiment_config()["intervals"]["level"])
    fig_metric_by_horizon(by_h, out, "bias", "12_bias_horizont_szerint.png",
                          "Átlagos torzítás (előrejelzett − megfigyelt) a horizont függvényében", ref_line=0.0)
    fig_scatter(bt, out)
    fig_timeseries(bt, out, h=12, model="xgboost")
    if "lstm" in set(bt.model):
        fig_timeseries(bt, out, h=12, model="lstm")
    fc_files = sorted(res.glob("forecast_issued_*.csv"))
    if fc_files:
        fc = pd.read_csv(fc_files[-1])
        fig_forecast_fan(monthly, fc, out, model="xgboost")
    for var in TARGETS:
        fig_importance(res, out, var)
    write_tables(res, extra, location_key, place)
    (res / "descriptive_stats.json").write_text(json.dumps(extra, indent=2), "utf-8")
