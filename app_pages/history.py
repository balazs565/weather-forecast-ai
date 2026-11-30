"""Historical data explorer (ERA5 monthly aggregates since 1950)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.config import TARGET_META, load_locations
from src.visualization.dashboard import (COLORS_DARK, DATE_AXIS, INK, VAR_SHORT, fmt_coord, get_json, get_monthly,
                                         hero, hu_table, kpi, month_hu, num, unit, var_label)
from src.visualization.style import MONTHS_HU

loc_key = st.session_state.get("active_location")
if loc_key is None:
    st.stop()
monthly = get_monthly(loc_key)
targets = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]
src = get_json(loc_key, "source")
qc = get_json(loc_key, "quality")
loc = load_locations()[loc_key]

hero("Történeti adatok",
     f"Óránkénti ERA5-reanalízisből képzett havi értékek, {month_hu(monthly.index[0])} – {month_hu(monthly.index[-1])}.",
     [f"Rácspont: {fmt_coord(src.get('grid_latitude'), src.get('grid_longitude'))} · "
      f"{num(src.get('grid_elevation_m'), 0)} m",
      f"{qc.get('months_total', len(monthly))} teljes hónap", "Forrás: Open-Meteo Historical Weather API"])

var = st.segmented_control("Változó", targets, default="temp_mean", format_func=VAR_SHORT.get) or "temp_mean"
meta = TARGET_META[var]
u = unit(var)
s = monthly[var]
how = "sum" if meta["agg"] == "sum" else "mean"
counts = s.groupby(s.index.year).count()
full = counts[counts == 12].index
annual = (s.groupby(s.index.year).sum() if how == "sum" else s.groupby(s.index.year).mean()).loc[full]
slope, intercept = np.polyfit(annual.index.to_numpy(float), annual.to_numpy(), 1)
normal = s[(s.index.year >= 1991) & (s.index.year <= 2020)].groupby(s[(s.index.year >= 1991) & (s.index.year <= 2020)].index.month).mean()
anom = s - normal.reindex(s.index.month).to_numpy()
last12 = anom.iloc[-12:].mean()
mx = s.idxmax()
mn = s.idxmin()
ann_unit = f"{u}/év" if how == "sum" else u

k = st.columns(4)
k[0].markdown(kpi(f"Éves {'összeg' if how == 'sum' else 'átlag'} (1991–2020)",
                  f"{num(annual.loc[1991:2020].mean(), 1)} {ann_unit}"), unsafe_allow_html=True)
k[1].markdown(kpi("Az éves értékek lineáris trendje", f"{num(slope * 10, 2, sign=True)} {ann_unit} / évtized",
                  f"legkisebb négyzetek, {annual.index[0]}–{annual.index[-1]}"), unsafe_allow_html=True)
k[2].markdown(kpi("Utolsó 12 hónap az 1991–2020-as átlaghoz képest", f"{num(last12, 2, sign=True)} {u}",
                  "átlagos havi anomália"), unsafe_allow_html=True)
k[3].markdown(kpi("Rekordhónap", f"{num(s.max(), 1)} {u}",
                  f"{month_hu(mx)} (minimum: {num(s.min(), 1)}, {month_hu(mn)})"), unsafe_allow_html=True)
st.markdown("")

tab1, tab2, tab3, tab4 = st.tabs(["Havi idősor", "Hosszú távú trend", "Évszakos menet", "Anomália-hőtérkép"])
with tab1:
    roll = s.rolling(12, min_periods=12).mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=s.index, y=s.values, name="Havi érték", mode="lines",
                             line=dict(color=COLORS_DARK["clim_30"], width=1), opacity=0.55,
                             hovertemplate=f"%{{y:.1f}} {u}"))
    fig.add_trace(go.Scatter(x=roll.index, y=roll.values, name="12 havi mozgóátlag", mode="lines",
                             line=dict(color=INK["primary"], width=2),
                             hovertemplate=f"%{{y:.1f}} {u}"))
    fig.update_layout(height=430, hovermode="x unified", yaxis_title=f"{var_label(var)} ({u})",
                      xaxis=dict(DATE_AXIS, rangeslider=dict(visible=True, thickness=0.06)))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with tab2:
    roll11 = annual.rolling(11, center=True, min_periods=6).mean()
    fig = go.Figure()
    if how == "sum":
        fig.add_trace(go.Bar(x=annual.index, y=annual.values, name="Éves összeg", marker_color=COLORS_DARK["clim_30"],
                             opacity=0.8, hovertemplate=f"%{{y:.0f}} {u}"))
    else:
        fig.add_trace(go.Scatter(x=annual.index, y=annual.values, name="Éves átlag", mode="lines+markers",
                                 line=dict(color=INK["muted"], width=1.2), marker=dict(size=5),
                                 hovertemplate=f"%{{y:.2f}} {u}"))
    fig.add_trace(go.Scatter(x=roll11.index, y=roll11.values, name="11 éves központos mozgóátlag", mode="lines",
                             line=dict(color=COLORS_DARK["clim_30"] if how != "sum" else INK["primary"], width=2.5)))
    fig.add_trace(go.Scatter(x=annual.index, y=intercept + slope * annual.index.to_numpy(float),
                             name=f"Lineáris trend ({num(slope * 10, 2, sign=True)} {ann_unit}/évtized)", mode="lines",
                             line=dict(color=COLORS_DARK["xgboost"], width=2, dash="dash")))
    fig.update_layout(height=430, hovermode="x unified", yaxis_title=f"{ann_unit}", xaxis=dict(tickformat="d"))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.caption("Csak a teljes naptári évek láthatók. A lineáris trend a változást összegzi, nem előrejelzés.")

with tab3:
    fig = go.Figure()
    months = list(range(1, 13))
    for name, (a, b), color in [("1961–1990", (1961, 1990), COLORS_DARK["clim_30"]),
                                ("1991–2020", (1991, 2020), COLORS_DARK["xgboost"])]:
        sub = s[(s.index.year >= a) & (s.index.year <= b)]
        g = sub.groupby(sub.index.month)
        q25, q75, mean = g.quantile(0.25), g.quantile(0.75), g.mean()
        fig.add_trace(go.Scatter(x=months + months[::-1], y=list(q75) + list(q25[::-1]), fill="toself",
                                 fillcolor=color + "22", line=dict(width=0), hoverinfo="skip", showlegend=False))
        fig.add_trace(go.Scatter(x=months, y=mean, name=f"{name} átlaga", mode="lines+markers",
                                 line=dict(color=color, width=2), marker=dict(size=7),
                                 hovertemplate=f"%{{y:.1f}} {u}<extra>{name}</extra>"))
    fig.update_layout(height=420, hovermode="x unified", yaxis_title=f"{var_label(var)} ({u})",
                      xaxis=dict(tickmode="array", tickvals=months, ticktext=MONTHS_HU))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.caption("Vonalak: a két WMO-normálidőszak átlaga. Sáv: interkvartilis terjedelem (25–75. percentilis).")

with tab4:
    grid = anom.to_frame("a")
    grid["year"], grid["month"] = grid.index.year, grid.index.month
    piv = grid.pivot(index="year", columns="month", values="a")
    lim = float(np.nanquantile(np.abs(piv.to_numpy()), 0.98))
    scale = [[0, "#6da7ec"], [0.25, "#2a78d6"], [0.5, "#383835"], [0.75, "#d04545"], [1, "#f28b8a"]]
    if var == "precip_total":
        scale = [[0, "#f28b8a"], [0.25, "#d04545"], [0.5, "#383835"], [0.75, "#2a78d6"], [1, "#6da7ec"]]
    fig = go.Figure(go.Heatmap(z=piv.to_numpy(), x=[MONTHS_HU[m - 1] for m in piv.columns], y=piv.index,
                               colorscale=scale, zmin=-lim, zmax=lim, xgap=1, ygap=1,
                               colorbar=dict(title=dict(text=u), thickness=10),
                               hovertemplate=f"%{{y}}. %{{x}}<br>anomália: %{{z:+.1f}} {u}<extra></extra>"))
    fig.update_layout(height=760, yaxis=dict(autorange="reversed", dtick=5, tickformat="d"))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.caption("Eltérés az 1991–2020-as havi normáltól. Szürke = a normál közelében. "
               + ("Kék = csapadékosabb, piros = szárazabb." if var == "precip_total"
                  else "Piros = a normál felett, kék = a normál alatt."))

with st.expander("Adatforrás, mértékegységek és minőségellenőrzés"):
    st.markdown(f"""
* **Termék:** ERA5-reanalízis (ECMWF / Copernicus C3S) az Open-Meteo Historical Weather API-n keresztül
  (`models=era5`), óránkénti adatok. Rácspont: **{fmt_coord(src.get('grid_latitude'), src.get('grid_longitude'))}**
  (kért koordináta: {fmt_coord(src.get('requested_latitude'), src.get('requested_longitude'))}; a legközelebbi
  szárazföldi rácspont).
* **A reanalízis nem állomási mérés.** Az értékek egy adatasszimilációs időjárási modell rácsponti átlagai, nem
  egyetlen meteorológiai állomás mérései. A napfénytartamot az Open-Meteo a közvetlen sugárzásból *származtatja*
  (WMO-küszöb: 120 W/m²), ezért rendszeresen magasabb a napfénytartam-mérők adatainál.
* **Aggregálás:** helyi idő szerinti naptári hónapok ({loc.timezone}, a nyári időszámítás figyelembevételével).
  Hőmérséklet, szél: az óránkénti értékek átlaga. Csapadék: havi összeg. Napfénytartam: az óránkénti másodpercek
  havi összege, órában.
* **Minőségellenőrzés:** {sum(v['implausible'] for v in qc.get('hourly_qc', {}).values())} fizikailag
  valószínűtlen óránkénti érték, {sum(qc.get('months_set_missing', {}).values())} hiányzónak jelölt hónap,
  {len(qc.get('robust_outliers_flagged', []))} statisztikailag kiugró hónap (megtartva; valódi szélsőségek).
""")
    if qc.get("robust_outliers_flagged"):
        out = pd.DataFrame(qc["robust_outliers_flagged"])
        out["variable"] = out.variable.map(lambda v: var_label(v) if v in TARGET_META else v)
        out["month"] = [month_hu(p) for p in pd.PeriodIndex(out.month, freq="M")]
        out = out.rename(columns={"variable": "Változó", "month": "Hónap", "value": "Érték", "robust_z": "Robusztus z"})
        st.dataframe(hu_table(out, {"Érték": 1, "Robusztus z": 2}), hide_index=True, use_container_width=True)
