"""Main dashboard: estimate the monthly conditions of a selected future month."""
from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

from src.config import load_locations
from src.visualization.dashboard import (COLORS_DARK, INK, fmt, fmt_coord, get_engine, get_json, hero, hu_table,
                                         loc_display, metric_card, model_label, month_hu, num, trained_locations,
                                         unit, var_label)
from src.visualization.style import MONTHS_HU_FULL

loc_key = st.session_state.get("active_location")
if loc_key is None:
    st.stop()

engine = get_engine(loc_key)
locs = load_locations()
loc = locs[loc_key]
issue = engine.issue_month
level = int(round(engine.calibrator.level * 100))
targets = engine.ctx.cfg["targets"]
src_meta = get_json(loc_key, "source")

hero("Hosszú távú havi időjárásbecslés",
     f"{loc_display(loc)} · a várható havi időjárási viszonyok statisztikai becslése 1–{engine.max_horizon} hónapra "
     "előre, empirikusan kalibrált bizonytalansággal.",
     [f"📍 ERA5-rácspont: {fmt_coord(src_meta.get('grid_latitude'), src_meta.get('grid_longitude'))}",
      f"🗓️ Utolsó teljes hónap: {month_hu(issue)}",
      f"🎯 {level}%-os előrejelzési intervallumok",
      "🧪 Gördülő backtesttel ellenőrizve (2010–2026)"])

# ---------------------------------------------------------------- controls
if "fc_request" not in st.session_state:
    default_year = 2027 if issue.year <= 2027 else issue.year + 1
    st.session_state["fc_request"] = {"location": loc_key, "year": default_year, "month": 8, "model": "xgboost"}
req = st.session_state["fc_request"]

trained = [k for k, ok in trained_locations().items() if ok]
years = list(range(issue.year, issue.year + 6))
models = engine.available_models
with st.form("forecast_form", border=False):
    c0, c1, c2, c3, c4 = st.columns([1.5, 0.9, 1.1, 1.4, 1.1], vertical_alignment="bottom")
    f_loc = c0.selectbox("Helyszín", trained, index=trained.index(loc_key), format_func=lambda k: loc_display(locs[k]))
    f_year = c1.selectbox("Év", years, index=years.index(req["year"]) if req["year"] in years else 0)
    f_month = c2.selectbox("Hónap", list(range(1, 13)), index=req["month"] - 1,
                           format_func=lambda m: MONTHS_HU_FULL[m - 1].capitalize())
    f_model = c3.selectbox("Modell", models, index=models.index(req["model"]) if req["model"] in models else 0,
                           format_func=model_label,
                           help="Az XGBoost és az LSTM betanított gépi tanulási modellek; a klimatológiai modellek "
                                "azok az alapmodellek, amelyeknél a gépi tanulásnak jobbnak kell lennie.")
    submitted = c4.form_submit_button("Becslés készítése", type="primary", use_container_width=True)

if submitted:
    st.session_state["fc_request"] = {"location": f_loc, "year": f_year, "month": f_month, "model": f_model}
    if f_loc != loc_key:
        st.session_state["location"] = f_loc
        st.session_state["location_key"] = f_loc
        st.rerun()
    req = st.session_state["fc_request"]

with st.spinner("A betanított modellek futtatása…"):
    result = engine.forecast_target(req["year"], req["month"])
target = result.target_month
model = req["model"]

# ---------------------------------------------------------------- status line
st.markdown(
    f"#### {month_hu(target)} · {model_label(model)}"
    f"<span style='color:{INK['muted']}; font-weight:400; font-size:.9rem'> &nbsp; {result.horizon} hónapos horizont, "
    f"kiindulás: {month_hu(issue)}</span>",
    unsafe_allow_html=True)
for w in result.warnings:
    st.warning(w, icon="⚠️")

if result.status == "out_of_range":
    st.stop()

if result.status == "observed":
    cols = st.columns(4)
    for col, var in zip(cols, targets):
        v = float(result.table.set_index("variable").loc[var, "obs"])
        col.metric(var_label(var), f"{fmt(v, var)} {unit(var)}", help="ERA5-reanalízisből számított (megfigyelt) érték")
    st.stop()

table = result.table
if model not in set(table.model):
    st.info(f"{model_label(model)}: a validált horizonton túl nem érhető el, ezért a 30 éves klimatológia látható.")
    model = "clim_30"
sel = table[table.model == model].set_index("variable")

# ---------------------------------------------------------------- metric cards
cols = st.columns(4, gap="small")
for col, var in zip(cols, targets):
    with col:
        st.markdown(metric_card(var, sel.loc[var].to_dict(), level, model), unsafe_allow_html=True)

st.markdown("")
st.markdown(
    f"""<div class="wf-note"><b>Hogyan értelmezendő?</b> Az értékek a célhónapban ({month_hu(target)}) <i>várható</i>
viszonyok becslései, amelyek a {month_hu(issue)}ig elérhető megfigyelésekből készültek ({result.horizon} hónapos
horizont). A {level}%-os előrejelzési intervallumot a korábbi backtestek mintán kívüli hibáin kalibráltuk: hasonló
helyzetekben az esetek kb. {level}%-a esett ilyen intervallumba, vagyis nagyjából minden
{round(100 / (100 - level))}. hónap várhatóan <i>kívül</i> esik rajta. Ez nem garancia. A 10 hónapnál távolabbi havi
időjárást a kaotikus változékonyság uralja; a kártyákon látható <b>skilljelzés</b> mutatja, hogy a modell ezen a
horizonton a 2010–2026-os backtestekben valóban jobb volt-e a 30 éves klimatológiánál. Ahol nem, a becslést
klimatológiai várakozásként érdemes kezelni.</div>""",
    unsafe_allow_html=True)
st.page_link("app_pages/learning.py", label="Mit becsült volna a modell tanítás előtt? Összehasonlítás a „Hogyan tanult?” "
             "oldalon", icon=":material/school:")

# ---------------------------------------------------------------- model comparison
st.markdown("### Az összes modell összehasonlítása erre a hónapra")
order = [m for m in ("xgboost", "lstm", "clim_30", "trend_30", "clim_all") if m in set(table.model)]
fig = make_subplots(rows=1, cols=4, subplot_titles=[f"{var_label(v)} ({unit(v)})" for v in targets],
                    horizontal_spacing=0.06)
for k, var in enumerate(targets, start=1):
    sub = table[table.variable == var].set_index("model")
    clim = float(sub["clim_30"].iloc[0])
    for m in order:
        r = sub.loc[m]
        has_pi = not np.isnan(r["lo"])
        fig.add_trace(go.Scatter(
            x=[r["pred"]], y=[model_label(m)], mode="markers",
            marker=dict(size=11, color=COLORS_DARK[m], line=dict(width=2, color="#171a23")),
            error_x=dict(type="data", symmetric=False, array=[r["hi"] - r["pred"]] if has_pi else [0],
                         arrayminus=[r["pred"] - r["lo"]] if has_pi else [0], color=COLORS_DARK[m], thickness=2, width=0),
            name=model_label(m), showlegend=(k == 1), legendgroup=m,
            hovertemplate=(f"<b>{model_label(m)}</b><br>becslés: %{{x:.1f}} {unit(var)}"
                           + (f"<br>{level}%-os intervallum: {num(r['lo'])} – {num(r['hi'])}" if has_pi else "")
                           + "<extra></extra>")),
            row=1, col=k)
    fig.add_vline(x=clim, line=dict(color=INK["secondary"], width=1, dash="dot"), row=1, col=k)
    fig.update_yaxes(showticklabels=(k == 1), row=1, col=k, autorange="reversed")
fig.update_layout(height=330, legend=dict(y=-0.25, yanchor="top"), margin=dict(t=40, b=10))
fig.update_annotations(font_size=12)
st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
st.caption("Pont: becslés · vonal: kalibrált előrejelzési intervallum · pontozott vonal: ugyanazon hónap 30 éves átlaga.")

with st.expander("Táblázatos nézet"):
    view = table.copy()
    view["Modell"] = view.model.map(model_label)
    view["Változó"] = view.variable.map(lambda v: f"{var_label(v)} ({unit(v)})")
    cols_out = ["Változó", "Modell", "pred", "lo", "hi", "clim_30", "clim_all"]
    if "backtest_mae_skill" in view:
        view["Backtest-skill a Klim-30-hoz (%)"] = view["backtest_mae_skill"] * 100
        cols_out.append("Backtest-skill a Klim-30-hoz (%)")
    view = view[cols_out].rename(columns={"pred": "Becslés", "lo": f"{level}%-os alsó határ",
                                          "hi": f"{level}%-os felső határ", "clim_30": "30 éves átlag",
                                          "clim_all": "A teljes időszak átlaga"})
    st.dataframe(hu_table(view, {c: 1 for c in view.columns[2:]}), hide_index=True, use_container_width=True)
