"""Shared building blocks for the Streamlit dashboard: theme, cached loaders, HTML cards."""
from __future__ import annotations

import html
import json

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

from src.config import ARTIFACTS_DIR, TARGET_META, load_locations, location_dirs
from src.visualization.style import COLORS_DARK, INK_DARK, MODEL_LABEL_HU, MODEL_ORDER, MONTHS_HU, MONTHS_HU_FULL

INK = INK_DARK
STATUS = {"good": "#0ca30c", "warning": "#fab219", "critical": "#d03b3b"}
VAR_ICON = {"temp_mean": "🌡️", "precip_total": "🌧️", "wind_mean": "💨", "sunshine_total": "☀️"}
VAR_SHORT = {"temp_mean": "Hőmérséklet", "precip_total": "Csapadék", "wind_mean": "Szélsebesség",
             "sunshine_total": "Napfénytartam"}
COUNTRY_HU = {"Romania": "Románia", "Hungary": "Magyarország", "United Kingdom": "Egyesült Királyság",
              "Russia": "Oroszország", "United States": "Egyesült Államok"}
# Plotly date axes: Hungarian-style numeric dates instead of English month names.
HOVER_MONTH = "%Y. %m."
DATE_AXIS = dict(hoverformat=HOVER_MONTH, tickformatstops=[
    dict(dtickrange=[None, 28 * 86_400_000], value="%Y. %m. %d."),
    dict(dtickrange=["M1", "M11"], value="%Y. %m."),
    dict(dtickrange=["M12", None], value="%Y")])

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root {
  --wf-surface: #0f1117; --wf-card: #171a23; --wf-card-2: #1d212c;
  --wf-border: rgba(255,255,255,0.08); --wf-ink: #f0efec; --wf-ink-2: #c3c2b7; --wf-muted: #898781;
  --wf-accent: #3987e5; --wf-good: #0ca30c; --wf-warn: #fab219;
}
html, body, [class*="css"], .stMarkdown, .stText, button, input, select, textarea {
  font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif !important;
}
.block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1280px; }
h1, h2, h3 { letter-spacing: -0.01em; }
.wf-hero { padding: 1.4rem 1.6rem; border-radius: 16px; border: 1px solid var(--wf-border);
  background: radial-gradient(1200px 300px at 0% 0%, rgba(57,135,229,0.16), transparent 60%),
              linear-gradient(180deg, #151925 0%, #11141c 100%); margin-bottom: 1.2rem; }
.wf-hero h1 { font-size: 1.75rem; font-weight: 700; margin: 0 0 .25rem 0; color: var(--wf-ink); }
.wf-hero p { color: var(--wf-ink-2); margin: 0; font-size: .95rem; }
.wf-chip { display: inline-flex; align-items: center; gap: .35rem; padding: .18rem .6rem; border-radius: 999px;
  border: 1px solid var(--wf-border); background: rgba(255,255,255,0.04); color: var(--wf-ink-2);
  font-size: .78rem; margin-right: .4rem; margin-top: .55rem; }
.wf-card { position: relative; background: var(--wf-card); border: 1px solid var(--wf-border); border-radius: 16px;
  padding: 1.05rem 1.15rem 0.9rem 1.15rem; height: 100%; animation: wfFade .45s ease both; }
.wf-card:hover { border-color: rgba(255,255,255,0.16); }
.wf-card-head { display:flex; align-items:center; gap:.5rem; color: var(--wf-ink-2); font-size: .86rem; font-weight: 500; }
.wf-value { font-size: 2.15rem; font-weight: 650; color: var(--wf-ink); margin-top: .35rem; line-height: 1.1; }
.wf-unit { font-size: 1rem; font-weight: 500; color: var(--wf-ink-2); margin-left: .3rem; }
.wf-interval { color: var(--wf-ink-2); font-size: .82rem; margin-top: .2rem; font-variant-numeric: tabular-nums; }
.wf-range { position: relative; height: 22px; margin: .65rem 0 .35rem 0; }
.wf-range .track { position:absolute; top:10px; left:0; right:0; height:2px; background: #2c2c2a; border-radius:2px; }
.wf-range .band { position:absolute; top:6px; height:10px; border-radius:5px; background: rgba(57,135,229,0.35); }
.wf-range .dot { position:absolute; top:4px; width:14px; height:14px; margin-left:-7px; border-radius:50%;
  background: var(--wf-accent); box-shadow: 0 0 0 2px var(--wf-card); }
.wf-range .tick { position:absolute; top:2px; width:2px; height:18px; margin-left:-1px; background: var(--wf-ink-2); }
.wf-rows { display:grid; grid-template-columns: 1fr auto; row-gap:.25rem; column-gap: .8rem; font-size: .82rem;
  margin-top: .5rem; padding-top: .55rem; border-top: 1px solid var(--wf-border); font-variant-numeric: tabular-nums; }
.wf-rows span { color: var(--wf-muted); }
.wf-rows b { color: var(--wf-ink); font-weight: 550; text-align: right; }
.wf-status { margin-top: .7rem; font-size: .78rem; padding: .4rem .55rem; border-radius: 10px; color: var(--wf-ink);
  background: rgba(255,255,255,0.035); border: 1px solid var(--wf-border); display:flex; gap:.45rem; align-items:flex-start; }
.wf-status .ico { font-weight: 700; }
.wf-note { color: var(--wf-ink-2); font-size: .86rem; line-height: 1.55; background: var(--wf-card);
  border: 1px solid var(--wf-border); border-radius: 14px; padding: .9rem 1.1rem; }
.wf-kpi { background: var(--wf-card); border:1px solid var(--wf-border); border-radius: 14px; padding: .8rem 1rem; }
.wf-kpi .l { color: var(--wf-muted); font-size: .78rem; } .wf-kpi .v { color: var(--wf-ink); font-size: 1.35rem; font-weight: 650; }
.wf-kpi .s { color: var(--wf-ink-2); font-size: .76rem; }
.wf-ba { display:flex; align-items:flex-end; gap:.6rem; margin-top:.45rem; }
.wf-ba .l { color: var(--wf-muted); font-size: .74rem; }
.wf-ba .v { font-size: 1.6rem; font-weight: 650; line-height: 1.15; color: var(--wf-ink); font-variant-numeric: tabular-nums; }
.wf-ba .v.before { color: var(--wf-ink-2); }
.wf-ba .v span { font-size: .85rem; font-weight: 500; color: var(--wf-ink-2); margin-left: .2rem; }
.wf-ba .arrow { color: var(--wf-muted); font-size: 1.1rem; padding-bottom: .3rem; }
div[data-testid="stForm"] { background: var(--wf-card); border: 1px solid var(--wf-border); border-radius: 16px; padding: 1rem 1.1rem .4rem 1.1rem; }
div[data-testid="stExpander"] details { border-radius: 12px; border-color: var(--wf-border); }
.stTabs [data-baseweb="tab-list"] { gap: .25rem; }
@keyframes wfFade { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { .wf-card { animation: none; } }
@media (max-width: 640px) { .wf-value { font-size: 1.7rem; } .wf-hero h1 { font-size: 1.35rem; } }
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def register_plotly_theme() -> None:
    tmpl = go.layout.Template()
    tmpl.layout = go.Layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, system-ui, Segoe UI, sans-serif", color=INK["secondary"], size=12),
        title=dict(font=dict(color=INK["primary"], size=15), x=0, xanchor="left"),
        colorway=[COLORS_DARK[m] for m in MODEL_ORDER],
        xaxis=dict(gridcolor=INK["grid"], linecolor=INK["axis"], zeroline=False, tickcolor=INK["axis"]),
        yaxis=dict(gridcolor=INK["grid"], linecolor=INK["axis"], zeroline=False, tickcolor=INK["axis"]),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#1d212c", bordercolor="#2c2c2a", font=dict(color=INK["primary"])),
        margin=dict(l=10, r=10, t=50, b=10),
        separators=", ",   # Hungarian: decimal comma, space as thousands separator
    )
    pio.templates["wf_dark"] = tmpl
    pio.templates.default = "plotly_dark+wf_dark"


# ------------------------------------------------------------------ loaders
def trained_locations() -> dict[str, bool]:
    # Checks the path directly: location_dirs() would create empty folders for untrained locations.
    return {k: (ARTIFACTS_DIR / k / "manifest.json").exists() for k in load_locations()}


@st.cache_resource(show_spinner="A betanított modellek betöltése…")
def get_engine(location_key: str):
    from src.forecasting.engine import ForecastEngine
    return ForecastEngine.load(location_key)


@st.cache_data(show_spinner=False)
def get_monthly(location_key: str) -> pd.DataFrame:
    from src.preprocessing.dataset import load_monthly
    df = load_monthly(location_key)
    df.index = df.index.to_timestamp()
    return df


@st.cache_data(show_spinner=False)
def get_result(location_key: str, name: str) -> pd.DataFrame | None:
    p = location_dirs(location_key)["results"] / name
    return pd.read_csv(p) if p.exists() else None


@st.cache_data(show_spinner=False)
def get_cross_location() -> pd.DataFrame | None:
    from src.evaluation.cross_location import SUMMARY_CSV
    return pd.read_csv(SUMMARY_CSV) if SUMMARY_CSV.exists() else None


@st.cache_data(show_spinner=False)
def get_json(location_key: str, kind: str) -> dict:
    d = location_dirs(location_key)
    path = {"manifest": d["artifacts"] / "manifest.json", "quality": d["processed"] / "quality_report.json",
            "source": d["processed"] / "source_metadata.json", "selected": d["artifacts"] / "selected_config.json",
            "learning": d["results"] / "learning_summary.json"}[kind]
    return json.loads(path.read_text("utf-8")) if path.exists() else {}


# --------------------------------------------------------------- formatting
def num(v, decimals: int = 1, sign: bool = False) -> str:
    """Hungarian number format: decimal comma, typographic minus, narrow space between thousands."""
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "–"
    v = float(v)
    if round(v, decimals) == 0:
        v = 0.0
    out = f"{abs(v):,.{decimals}f}".replace(",", "\u202f").replace(".", ",")
    if v < 0:
        return "−" + out
    return ("+" + out) if sign and v > 0 else out


def pct(fraction, decimals: int = 1) -> str:
    """Signed percentage from a fraction: 0.125 -> '+12,5%'."""
    return num(fraction * 100, decimals, sign=True) + "%"


def month_hu(p) -> str:
    """Period or timestamp -> '2027. augusztus'."""
    return f"{p.year}. {MONTHS_HU_FULL[p.month - 1]}"


def month_short_hu(p) -> str:
    """Period or timestamp -> '2027. aug.'."""
    return f"{p.year}. {MONTHS_HU[p.month - 1]}"


def unit(var: str) -> str:
    return "óra" if var == "sunshine_total" else TARGET_META[var]["unit"]


def var_label(var: str) -> str:
    return TARGET_META[var]["label_hu"]


def loc_display(loc) -> str:
    return f"{loc.display_hu}, {COUNTRY_HU.get(loc.country, loc.country)}"


def fmt_coord(lat, lon) -> str:
    """47.75, 23.0 -> '47,75° É, 23,00° K'; 40.75, -74.0 -> '40,75° É, 74,00° Ny'."""
    try:
        lat, lon = float(lat), float(lon)
    except (TypeError, ValueError):
        return "ismeretlen rácspont"
    return f"{num(abs(lat), 2)}° {'É' if lat >= 0 else 'D'}, {num(abs(lon), 2)}° {'K' if lon >= 0 else 'Ny'}"


def fmt(v: float, var: str) -> str:
    return num(v, 1 if var in ("temp_mean", "wind_mean") else 0)


def signed(v: float, var: str) -> str:
    if v is None or np.isnan(v):
        return "–"
    s = fmt(abs(v), var)
    if s.strip("0,") == "":
        return "±" + s
    return ("+" if v > 0 else "−") + s


def hu_table(df: pd.DataFrame, columns: dict[str, int]) -> pd.DataFrame:
    """Display copy of a table with numeric columns formatted the Hungarian way ({column: decimals})."""
    out = df.copy()
    for c, d in columns.items():
        if c in out:
            out[c] = out[c].map(lambda v, d=d: num(v, d))
    return out


def model_label(m: str) -> str:
    return MODEL_LABEL_HU.get(m, m)


def metric_card(var: str, row: dict, level: int, model: str) -> str:
    meta = TARGET_META[var]
    u = unit(var)
    pred, lo, hi = row.get("pred"), row.get("lo", np.nan), row.get("hi", np.nan)
    clim, clim_all, sd = row.get("clim_30"), row.get("clim_all", np.nan), row.get("std30", np.nan)
    accent = COLORS_DARK.get(model, "#3987e5")
    # Mini range: PI band, prediction dot, 30-yr mean tick, scaled to the climatological spread.
    lo_s = np.nanmin([lo, clim - 2.2 * sd, pred]) if not np.isnan(sd) else np.nanmin([lo, pred])
    hi_s = np.nanmax([hi, clim + 2.2 * sd, pred]) if not np.isnan(sd) else np.nanmax([hi, pred])
    span = max(hi_s - lo_s, 1e-9)

    def pos(v):
        return float(np.clip((v - lo_s) / span * 100, 0, 100))

    band = ""
    if not np.isnan(lo):
        band = (f'<div class="band" style="left:{pos(lo):.1f}%; width:{max(pos(hi) - pos(lo), 1):.1f}%; '
                f'background:{accent}55"></div>')
    interval = (f"{level}%-os előrejelzési intervallum · {fmt(lo, var)} – {fmt(hi, var)} {u}"
                if not np.isnan(lo) else "Ehhez a modellhez és horizonthoz nincs kalibrált intervallum")
    skill = row.get("backtest_mae_skill", np.nan)
    ci_lo, ci_hi = row.get("skill_ci_low", np.nan), row.get("skill_ci_high", np.nan)
    if model == "clim_30":
        status = ('<div class="wf-status"><span class="ico" style="color:#c3c2b7">●</span>'
                  '<span>Referenciamodell: a 30 éves klimatológiai várható érték.</span></div>')
    elif np.isnan(skill):
        status = ('<div class="wf-status"><span class="ico" style="color:#fab219">!</span>'
                  '<span>Ehhez a horizonthoz nincs backtest-eredmény.</span></div>')
    elif not np.isnan(ci_lo) and ci_lo > 0:
        status = (f'<div class="wf-status"><span class="ico" style="color:{STATUS["good"]}">✓</span>'
                  f'<span><b>Igazolt skill</b> ezen a horizonton: a backtestekben {pct(skill)} a klimatológiához '
                  f'képest (MAE-skill, 95%-os intervallum: {pct(ci_lo)} … {pct(ci_hi)}).</span></div>')
    else:
        ci = f" (95%-os intervallum: {pct(ci_lo)} … {pct(ci_hi)})" if not np.isnan(ci_lo) else ""
        status = (f'<div class="wf-status"><span class="ico" style="color:{STATUS["warning"]}">!</span>'
                  f'<span><b>Nincs igazolt skill</b> a klimatológiához képest ezen a horizonton: '
                  f'{pct(skill)}{ci}. Az értéket klimatológiai várakozásként érdemes kezelni.</span></div>')
    return f"""
<div class="wf-card">
  <div class="wf-card-head">{VAR_ICON[var]} {html.escape(meta['label_hu'])}</div>
  <div class="wf-value">{fmt(pred, var)}<span class="wf-unit">{u}</span></div>
  <div class="wf-interval">{interval}</div>
  <div class="wf-range" title="Sáv: előrejelzési intervallum · pont: becslés · jel: 30 éves átlag">
    <div class="track"></div>{band}
    <div class="tick" style="left:{pos(clim):.1f}%"></div>
    <div class="dot" style="left:{pos(pred):.1f}%; background:{accent}"></div>
  </div>
  <div class="wf-rows">
    <span>30 éves átlag (ugyanez a hónap)</span><b>{fmt(clim, var)} {u}</b>
    <span>Eltérés a 30 éves átlagtól</span><b>{signed(pred - clim, var)} {u}</b>
    <span>A teljes időszak átlaga (1950 óta)</span><b>{fmt(clim_all, var)} {u}</b>
  </div>
  {status}
</div>"""


def _skill_text(skill: float, ci_low: float = np.nan, ci_high: float = np.nan) -> str:
    """'+15,3% ✓' when significantly better than climatology, '−1,2% ↓' when significantly worse."""
    if skill is None or np.isnan(skill):
        return "–"
    mark = " ✓" if ci_low > 0 else (" ↓" if ci_high < 0 else "")
    return pct(skill) + mark


def before_after_card(var: str, before: float, after: float, clim: float, skill_before: dict, skill_after: dict,
                      accent: str) -> str:
    """Card comparing the untrained and the trained model's estimate for one variable."""
    u = unit(var)
    sb = _skill_text(skill_before.get("skill", np.nan), skill_before.get("ci_low", np.nan),
                     skill_before.get("ci_high", np.nan))
    sa = _skill_text(skill_after.get("skill", np.nan), skill_after.get("ci_low", np.nan),
                     skill_after.get("ci_high", np.nan))
    return f"""
<div class="wf-card">
  <div class="wf-card-head">{VAR_ICON[var]} {html.escape(var_label(var))}</div>
  <div class="wf-ba">
    <div><div class="l">Tanítás előtt</div><div class="v before">{fmt(before, var)}<span>{u}</span></div></div>
    <div class="arrow">→</div>
    <div><div class="l">Tanítás után</div><div class="v" style="color:{accent}">{fmt(after, var)}<span>{u}</span></div></div>
  </div>
  <div class="wf-rows">
    <span>30 éves átlag (ugyanez a hónap)</span><b>{fmt(clim, var)} {u}</b>
    <span>Eltérés az átlagtól – előtte</span><b>{signed(before - clim, var)} {u}</b>
    <span>Eltérés az átlagtól – utána</span><b>{signed(after - clim, var)} {u}</b>
    <span>Backtest-skill 2010–2026 – előtte</span><b>{sb}</b>
    <span>Backtest-skill 2010–2026 – utána</span><b>{sa}</b>
  </div>
</div>"""


def hero(title: str, subtitle: str, chips: list[str]) -> None:
    chip_html = "".join(f'<span class="wf-chip">{html.escape(c)}</span>' for c in chips)
    st.markdown(f'<div class="wf-hero"><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p>{chip_html}</div>',
                unsafe_allow_html=True)


def kpi(label: str, value: str, sub: str = "") -> str:
    return f'<div class="wf-kpi"><div class="l">{html.escape(label)}</div><div class="v">{html.escape(value)}</div>' \
           f'<div class="s">{html.escape(sub)}</div></div>'


def location_picker(key: str = "location") -> str | None:
    """Sidebar location selector; returns the key of a trained location or None."""
    locs = load_locations()
    trained = trained_locations()
    options = [k for k in locs if trained[k]] + [k for k in locs if not trained[k]]
    default = st.session_state.get("location_key", options[0])
    choice = st.sidebar.selectbox(
        "Helyszín", options, index=options.index(default) if default in options else 0,
        format_func=lambda k: loc_display(locs[k]) + ("" if trained[k] else " · nincs betanítva"), key=key)
    st.session_state["location_key"] = choice
    if not trained[choice]:
        st.warning(f"{loc_display(locs[choice])}: ehhez a helyszínhez még nincsenek betanított modellek. A modellek "
                   "helyszínenként készülnek, egyik városról a másikra nem vihetők át. Tanítás:")
        st.code(f"python -m src.pipeline all --location {choice}", language="bash")
        return None
    return choice
