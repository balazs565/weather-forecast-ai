"""Model evaluation: rolling-origin backtest results (test period 2010 onward)."""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.visualization.dashboard import (COLORS_DARK, DATE_AXIS, INK, VAR_SHORT, get_cross_location, get_json,
                                         get_result, hero, hu_table, kpi, model_label, month_hu, month_short_hu, num,
                                         pct, unit, var_label)
from src.visualization.style import MODEL_ORDER

loc_key = st.session_state.get("active_location")
if loc_key is None:
    st.stop()
by_h = get_result(loc_key, "metrics_by_horizon.csv")
bt = get_result(loc_key, "backtest_predictions.csv")
boot_all = get_result(loc_key, "skill_bootstrap.csv")
overall = get_result(loc_key, "metrics_overall.csv")
if boot_all is not None and "reference" not in boot_all:
    boot_all["reference"] = "clim_30"
boot = boot_all[boot_all.reference == "clim_30"] if boot_all is not None else None
boot_trend = boot_all[boot_all.reference == "trend_30"] if boot_all is not None else None
if by_h is None or bt is None:
    st.error("Nincs backtest-eredmény. Futtatás: python -m src.pipeline backtest --location " + loc_key)
    st.stop()
targets = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]
models = [m for m in MODEL_ORDER if m in set(by_h.model)]
n_fc = int(bt[bt.model == "clim_30"].shape[0])


def _verdict(row) -> str:
    return "szignifikáns" if row.ci_low > 0 else ("szignifikánsan rosszabb" if row.ci_high < 0 else "nem szignifikáns")


hero("Modellértékelés",
     "Gördülő kiindulópontú backtest: a modellek évente újratanulnak a bővülő adatsoron, és minden hónapban csak az "
     "akkor elérhető információval készítenek előrejelzést. Az alábbi számok mind valódi, mintán kívüli eredmények.",
     [f"Tesztidőszak célhónapjai: {month_hu(pd.Period(bt.target_month.min(), 'M'))} – "
      f"{month_hu(pd.Period(bt.target_month.max(), 'M'))}",
      f"{num(n_fc, 0)} ellenőrzött előrejelzés modellenként", "Referencia: 30 éves klimatológia"])

# ------------------------------------------------------------- headline KPIs
st.markdown("#### Jobb-e a gépi tanulás a klimatológiánál? (összes horizont, 1–18 hónap)")
cols = st.columns(4)
for col, var in zip(cols, targets):
    sub = boot[(boot.variable == var) & (boot.horizon_band == "all") & boot.model.isin(["xgboost", "lstm"])]
    best = sub.sort_values("skill", ascending=False).iloc[0]
    col.markdown(kpi(f"{VAR_SHORT[var]} · legjobb ML a Klim-30-hoz képest", pct(best.skill),
                     f"{model_label(best.model)} · 95%-os intervallum: {pct(best.ci_low)} … {pct(best.ci_high)} "
                     f"({_verdict(best)})"), unsafe_allow_html=True)
st.caption("Skill = 1 − MAE(modell) / MAE(30 éves klimatológia). A pozitív érték kisebb hibát jelent, mint a "
           "klimatológiáé. Konfidenciaintervallumok: célévekre vett páros blokk-bootstrap.")

if boot_trend is not None and len(boot_trend):
    cols = st.columns(4)
    for col, var in zip(cols, targets):
        sub = boot_trend[(boot_trend.variable == var) & (boot_trend.horizon_band == "all")]
        if sub.empty:
            continue
        best = sub.sort_values("skill", ascending=False).iloc[0]
        col.markdown(kpi(f"{VAR_SHORT[var]} · legjobb ML a Trend-30-hoz képest", pct(best.skill),
                         f"{model_label(best.model)} · 95%-os intervallum: {pct(best.ci_low)} … {pct(best.ci_high)} "
                         f"({_verdict(best)})"), unsafe_allow_html=True)
    st.caption("Szigorúbb próba: ugyanez az összehasonlítás a célévre extrapolált 30 éves lineáris trenddel szemben. "
               "A hőmérsékletnél a gépi tanulás Klim-30-hoz mért előnyének nagy része a felmelegedési trendből ered.")

# ------------------------------------------------------------- by horizon
st.markdown("### Hiba az előrejelzési horizont szerint")
c1, c2 = st.columns([1.3, 2])
var = c1.selectbox("Változó", targets, format_func=var_label)
metric = c2.segmented_control("Mutató", ["MAE", "RMSE", "MAE_skill", "bias", "coverage"], default="MAE",
                              format_func=lambda m: {"MAE": "MAE", "RMSE": "RMSE", "MAE_skill": "Skill a Klim-30-hoz",
                                                     "bias": "Torzítás", "coverage": "Intervallum-lefedettség"}[m]) \
    or "MAE"
u = unit(var)
sub = by_h[by_h.variable == var]
fig = go.Figure()
for m in models:
    s = sub[sub.model == m].sort_values("horizon")
    y = s[metric] * (100 if metric in ("MAE_skill", "coverage") else 1)
    fig.add_trace(go.Scatter(x=s.horizon, y=y, name=model_label(m), mode="lines+markers",
                             line=dict(color=COLORS_DARK[m], width=2), marker=dict(size=7, line=dict(width=2, color="#0f1117")),
                             hovertemplate=f"%{{y:.2f}}<extra>{model_label(m)}</extra>"))
ref = {"MAE_skill": 0, "bias": 0, "coverage": 80}.get(metric)
if ref is not None:
    fig.add_hline(y=ref, line=dict(color=INK["secondary"], width=1))
ylab = {"MAE": f"MAE ({u})", "RMSE": f"RMSE ({u})", "MAE_skill": "Skill a Klim-30-hoz (%)",
        "bias": f"Átlagos torzítás, becsült − megfigyelt ({u})",
        "coverage": "A 80%-os intervallumba eső esetek aránya (%)"}[metric]
fig.update_layout(height=420, hovermode="x unified", xaxis_title="Előrejelzési horizont (hónap)", yaxis_title=ylab,
                  xaxis=dict(dtick=1, hoverformat="d", ticksuffix=""))
st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

key = sub[sub.horizon.isin([1, 3, 6, 9, 12, 18])].copy()
key["Modell"] = key.model.map(model_label)
key["order"] = key.model.map({m: i for i, m in enumerate(MODEL_ORDER)})
key = key.sort_values(["horizon", "order"])
key["MAE_skill"] *= 100
key["coverage"] *= 100
key = key[["horizon", "Modell", "n", "MAE", "RMSE", "bias", "MAE_skill", "coverage", "mean_width"]].rename(
    columns={"horizon": "Horizont (hónap)", "n": "Esetszám", "bias": "Torzítás", "MAE_skill": "Skill (%)",
             "coverage": "Lefedettség (%)", "mean_width": "Átl. intervallumszélesség"})
st.dataframe(hu_table(key, {c: 2 for c in ["MAE", "RMSE", "Torzítás", "Skill (%)", "Lefedettség (%)",
                                           "Átl. intervallumszélesség"]}),
             hide_index=True, use_container_width=True)

with st.expander("Statisztikai szignifikancia (célévekre vett blokk-bootstrap)"):
    b = boot[boot.variable == var].copy()
    b["Modell"] = b.model.map(model_label)
    b["horizon_band"] = b.horizon_band.replace({"all": "összes"})
    for c in ("skill", "ci_low", "ci_high"):
        b[c] *= 100
    b = b[["horizon_band", "Modell", "skill", "ci_low", "ci_high", "p_not_better", "n_years"]].rename(
        columns={"horizon_band": "Horizontsáv (hónap)", "skill": "Skill (%)", "ci_low": "95%-os alsó határ",
                 "ci_high": "95%-os felső határ", "p_not_better": "P(nem jobb)", "n_years": "Célévek"})
    st.dataframe(hu_table(b, {c: 2 for c in ["Skill (%)", "95%-os alsó határ", "95%-os felső határ", "P(nem jobb)"]}),
                 hide_index=True, use_container_width=True)

# ------------------------------------------------------------- actual vs predicted
st.markdown("### Megfigyelt és becsült értékek")
c1, c2 = st.columns([1, 2])
h = c1.select_slider("Horizont (hónap)", options=list(range(1, 19)), value=12)
shown = c2.multiselect("Modellek", models, default=[m for m in ("clim_30", "xgboost", "lstm") if m in models],
                       format_func=model_label, max_selections=3, placeholder="Válassz modellt")
s = bt[(bt.variable == var) & (bt.horizon == h)]
col_a, col_b = st.columns([1, 1.6])
with col_a:
    fig = go.Figure()
    lo, hi = np.nanmin([s.obs.min(), s.pred.min()]), np.nanmax([s.obs.max(), s.pred.max()])
    fig.add_trace(go.Scatter(x=[lo, hi], y=[lo, hi], mode="lines", line=dict(color=INK["muted"], width=1),
                             showlegend=False, hoverinfo="skip"))
    for m in shown:
        q = s[s.model == m]
        fig.add_trace(go.Scatter(x=q.obs, y=q.pred, mode="markers", name=model_label(m),
                                 marker=dict(size=7, color=COLORS_DARK[m], opacity=0.7, line=dict(width=1, color="#0f1117")),
                                 customdata=[month_short_hu(p) for p in pd.PeriodIndex(q.target_month, freq="M")],
                                 hovertemplate="%{customdata}<br>megfigyelt: %{x:.1f}<br>becsült: %{y:.1f}"
                                               "<extra></extra>"))
    fig.update_layout(height=420, xaxis_title=f"Megfigyelt ({u})", yaxis_title=f"Becsült ({u})")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
with col_b:
    fig = go.Figure()
    o = s[s.model == "clim_30"].sort_values("target_month")
    t = pd.PeriodIndex(o.target_month, freq="M").to_timestamp()
    fig.add_trace(go.Scatter(x=t, y=o.obs, name="Megfigyelt", mode="lines", line=dict(color=INK["primary"], width=1.5)))
    for m in shown:
        q = s[s.model == m].sort_values("target_month")
        fig.add_trace(go.Scatter(x=pd.PeriodIndex(q.target_month, freq="M").to_timestamp(), y=q.pred,
                                 name=model_label(m), mode="lines", line=dict(color=COLORS_DARK[m], width=2)))
    fig.update_layout(height=420, hovermode="x unified", yaxis_title=f"{var_label(var)} ({u})", xaxis=DATE_AXIS)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
st.caption(f"Minden pont egy {h} hónappal a célhónap előtt, csak az akkor elérhető adatokból kiadott előrejelzés.")

# ------------------------------------------------------------- all locations
cross = get_cross_location()
if cross is not None and cross.location.nunique() > 1:
    st.markdown("### Érvényes ez más éghajlaton is?")
    st.caption("Minden város saját modelleket kapott, azonos protokollal hangolva és tesztelve. Skill a 30 éves "
               "klimatológiához képest az 1–18 hónapos horizontokon együtt, 95%-os blokk-bootstrap intervallummal.")
    cv = cross[cross.variable == var].copy()
    names = cv.name_hu if "name_hu" in cv else cv.name
    fig = go.Figure()
    order = list(dict.fromkeys(names))
    for k, m in enumerate(["trend_30", "xgboost", "lstm"]):
        if f"{m}_skill" not in cv:
            continue
        x = cv[f"{m}_skill"] * 100
        fig.add_trace(go.Scatter(
            x=x, y=names, mode="markers", name=model_label(m), orientation="h",
            marker=dict(size=10, color=COLORS_DARK[m], line=dict(width=2, color="#0f1117")),
            error_x=dict(type="data", symmetric=False, array=cv[f"{m}_ci_high"] * 100 - x,
                         arrayminus=x - cv[f"{m}_ci_low"] * 100, color=COLORS_DARK[m], thickness=2, width=0),
            offsetgroup=m, hovertemplate=f"%{{y}} · {model_label(m)}: %{{x:+.1f}}%<extra></extra>"))
    fig.add_vline(x=0, line=dict(color=INK["secondary"], width=1))
    fig.update_layout(height=120 + 55 * len(order), scattermode="group", xaxis_title="Skill a Klim-30-hoz (%)",
                      yaxis=dict(categoryorder="array", categoryarray=order[::-1]), legend=dict(y=1.12))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    tab = cv[["clim30_MAE", "clim30_bias", "xgboost_skill", "lstm_skill", "trend_30_skill"]].copy()
    tab.insert(0, "Helyszín", names)
    for c in ("xgboost_skill", "lstm_skill", "trend_30_skill"):
        tab[c] *= 100
    tab = tab.rename(columns={"clim30_MAE": f"Klim-30 MAE ({u})", "clim30_bias": f"Klim-30 torzítás ({u})",
                              "xgboost_skill": "XGBoost (%)", "lstm_skill": "LSTM (%)", "trend_30_skill": "Trend-30 (%)"})
    st.dataframe(hu_table(tab, {c: 2 for c in tab.columns[1:]}), hide_index=True, use_container_width=True)

# ------------------------------------------------------------- models explained
st.markdown("### A modellek")
sel = get_json(loc_key, "selected")
c = st.columns(3)
c[0].markdown("""**A) Klimatológiai alapmodellek**
* *Klim-30*: ugyanazon naptári hónap átlaga az utolsó 30 megfigyelt évből (havonta frissül).
* *Klim-összes*: az 1950 óta eltelt összes év átlaga.
* *Trend-30*: ugyanerre a 30 értékre illesztett lineáris trend, a célévre extrapolálva.

Egyik sem illeszt paramétert jövőbeli adatra. Egy gépi tanulási modell csak akkor hasznos, ha ezeknél jobb.""")
x = sel.get("xgboost", {})
c[1].markdown("**B) XGBoost** (változónként egy regressziós modell, a horizont bemeneti jellemző; közvetlen "
              "1–18 hónapos stratégia)\n\nCélváltozó: a 30 éves klimatológiához viszonyított standardizált anomália. "
              "Bemenetek: késleltetett anomáliák, gördülő átlagok és szórások (3–120 hónap), naptári kódolás, "
              "klimatológiai és trendstatisztikák.\n\n"
              + "\n".join(f"* {VAR_SHORT[v]}: ablak {d['window']} hónap, mélység {d['params']['max_depth']}, "
                          f"min_child_weight {d['params']['min_child_weight']}, λ {num(d['params']['reg_lambda'], 0)}"
                          for v, d in x.items()))
lstm = sel.get("lstm", {})
c[2].markdown(f"""**C) LSTM** (PyTorch)
* Bemenet: az utolsó {lstm.get('window', '?')} hónap × 14 csatorna (8 változó standardizált anomáliája, 10 éves
  gördülő anomáliák, hónapkódolás) + trendvektor
* 2 LSTM-réteg, rejtett méret: {lstm.get('hidden', '?')}, dropout 0,2 → teljesen összekötött réteg → 18 horizont ×
  4 változó
* Adam, maszkolt MSE, gradiensvágás (1,0), korai leállítás, 3 véletlenmagból álló együttes""")

with st.expander("Hiperparaméter-keresés (fejlesztési időszak: tanítás 1999-ig, validáció 2000–2009)"):
    tx = get_result(loc_key, "tuning_xgboost.csv")
    tl = get_result(loc_key, "tuning_lstm.csv")
    if tx is not None:
        st.markdown("**XGBoost** – validációs MAE konfigurációnként")
        tx = tx.copy()
        tx["variable"] = tx.variable.map(VAR_SHORT).fillna(tx.variable)
        tx = tx.rename(columns={"variable": "Változó", "window": "Ablak (hónap)", "n_trees": "Fák száma",
                                "val_MAE": "Validációs MAE", "val_MAE_clim30": "Klim-30 MAE",
                                "val_MAE_skill": "Skill", "seconds": "Idő (s)"})
        st.dataframe(hu_table(tx, {"reg_lambda": 0, "Validációs MAE": 3, "Klim-30 MAE": 3, "Skill": 4, "Idő (s)": 1}),
                     hide_index=True, use_container_width=True)
    if tl is not None:
        st.markdown("**LSTM** – validációs skill konfigurációnként")
        tl = tl.rename(columns={"window": "Ablak (hónap)", "hidden": "Rejtett méret",
                                "best_epochs": "Legjobb epochok", "mean_skill": "Átlagos skill", "seconds": "Idő (s)"})
        st.dataframe(hu_table(tl, {c: 4 for c in tl.columns if c.startswith("val_")} | {"Átlagos skill": 4,
                                                                                        "Idő (s)": 1}),
                     hide_index=True, use_container_width=True)
