"""Continuous timeline: observed history followed by 1-18 month estimates with interval bands."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.visualization.dashboard import (COLORS_DARK, DATE_AXIS, INK, VAR_SHORT, get_engine, get_monthly, hero,
                                         hu_table, model_label, month_hu, unit, var_label)

loc_key = st.session_state.get("active_location")
if loc_key is None:
    st.stop()
engine = get_engine(loc_key)
monthly = get_monthly(loc_key)
issue = engine.issue_month
level = int(round(engine.calibrator.level * 100))
targets = engine.ctx.cfg["targets"]

hero("Előrejelzési idővonal", "Megfigyelt reanalízis-adatok és modellbecslések egyetlen, folytonos tengelyen. "
     "A sávok a kalibrált előrejelzési intervallumok.", [f"A becslések a {month_hu(issue)}ig terjedő adatokból készültek"])

c1, c2, c3 = st.columns([2.1, 1.7, 1], vertical_alignment="bottom")
var = c1.segmented_control("Változó", targets, default=targets[0], format_func=VAR_SHORT.get,
                           selection_mode="single") or targets[0]
chosen = c2.multiselect("Modellek", engine.available_models, default=["xgboost", "clim_30"], format_func=model_label,
                        max_selections=3, placeholder="Válassz modellt",
                        help="Egyszerre legfeljebb három modell, hogy a sávok olvashatók maradjanak.")
years_back = c3.slider("Megjelenített múlt (év)", 1, 20, 5)

fc = engine.forecast_all()
u = unit(var)
hist = monthly[var].loc[(issue - 12 * years_back + 1).to_timestamp():issue.to_timestamp()]

fig = go.Figure()
fc_start = (issue + 1).to_timestamp()
fc_end = (issue + engine.max_horizon).to_timestamp()
fig.add_vrect(x0=issue.to_timestamp() + pd.Timedelta(days=15), x1=fc_end + pd.Timedelta(days=15),
              fillcolor="rgba(255,255,255,0.03)", line_width=0)
fig.add_trace(go.Scatter(x=hist.index, y=hist.values, name="Megfigyelt (ERA5)", mode="lines+markers",
                         line=dict(color=INK["primary"], width=2), marker=dict(size=4),
                         hovertemplate=f"megfigyelt: %{{y:.1f}} {u}<extra></extra>"))
for m in chosen:
    s = fc[(fc.variable == var) & (fc.model == m)].sort_values("horizon")
    t = pd.PeriodIndex(s.target_month, freq="M").to_timestamp()
    color = COLORS_DARK[m]
    if s["lo"].notna().any():
        fig.add_trace(go.Scatter(x=list(t) + list(t[::-1]), y=list(s.hi) + list(s.lo[::-1]), fill="toself",
                                 fillcolor=color + "33", line=dict(width=0), hoverinfo="skip", showlegend=False,
                                 legendgroup=m, name=f"{model_label(m)} {level}%-os intervallum"))
    # connect to the last observation so the timeline is continuous
    x = [hist.index[-1]] + list(t)
    y = [hist.values[-1]] + list(s.pred)
    custom = [[None, None]] + s[["lo", "hi"]].to_numpy().tolist()
    fig.add_trace(go.Scatter(x=x, y=y, name=model_label(m), mode="lines+markers", legendgroup=m,
                             line=dict(color=color, width=2, dash="solid"), marker=dict(size=6, line=dict(width=2, color="#0f1117")),
                             customdata=custom,
                             hovertemplate=(f"{model_label(m)}: %{{y:.1f}} {u}"
                                            f"<br>{level}%-os intervallum: %{{customdata[0]:.1f}} – "
                                            "%{customdata[1]:.1f}<extra></extra>")))
fig.add_vline(x=issue.to_timestamp() + pd.Timedelta(days=15), line=dict(color=INK["muted"], width=1))
fig.add_annotation(x=issue.to_timestamp(), y=1.0, yref="paper", text="◀ megfigyelt", showarrow=False, xanchor="right",
                   font=dict(color=INK["muted"], size=11))
fig.add_annotation(x=fc_start, y=1.0, yref="paper", text="becsült ▶", showarrow=False, xanchor="left",
                   font=dict(color=INK["muted"], size=11))
fig.update_layout(height=470, hovermode="x unified", yaxis_title=f"{var_label(var)} ({u})",
                  legend=dict(y=1.08), xaxis=DATE_AXIS)
st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

st.caption("Az előrejelzési tartomány halványan árnyékolt. Minden becslés ugyanabból a kiadási hónapból, közvetlenül "
           "az adott horizontra készül; a pontok nem rekurzívan, egymásra épülve keletkeznek.")

with st.expander("Táblázatos nézet"):
    tab = fc[(fc.variable == var) & (fc.model.isin(chosen))][["target_month", "horizon", "model", "pred", "lo", "hi",
                                                               "clim_30", "backtest_mae_skill"]].copy()
    tab["target_month"] = [month_hu(p) for p in pd.PeriodIndex(tab.target_month, freq="M")]
    tab["model"] = tab.model.map(model_label)
    tab["backtest_mae_skill"] = tab["backtest_mae_skill"] * 100
    tab = tab.rename(columns={"target_month": "Célhónap", "horizon": "Horizont (hónap)", "model": "Modell",
                              "pred": f"Becslés ({u})", "lo": f"{level}%-os alsó határ",
                              "hi": f"{level}%-os felső határ", "clim_30": "30 éves átlag",
                              "backtest_mae_skill": "Backtest-skill (%)"})
    st.dataframe(hu_table(tab, {c: 1 for c in tab.columns[3:]}), hide_index=True, use_container_width=True)
