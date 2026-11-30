"""How the models learned: untrained vs. trained models, and the training replayed step by step."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.visualization.dashboard import (COLORS_DARK, DATE_AXIS, INK, VAR_SHORT, before_after_card, get_json,
                                         get_result, hero, kpi, model_label, month_hu, num, pct, unit,
                                         var_label)

loc_key = st.session_state.get("active_location")
if loc_key is None:
    st.stop()
summary = get_json(loc_key, "learning")
curves = get_result(loc_key, "learning_lstm_curves.csv")
snaps = get_result(loc_key, "learning_lstm_snapshots.csv")
xchecks = get_result(loc_key, "learning_xgb_checkpoints.csv")
u_fc = get_result(loc_key, "untrained_forecast.csv")
u_boot = get_result(loc_key, "untrained_skill_bootstrap.csv")
u_h = get_result(loc_key, "untrained_metrics_by_horizon.csv")
targets = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]

hero("Hogyan tanultak a modellek?",
     "Mit becsülnének a modellek tanítás előtt, és mit a betanítás után; majd a tanítás lépésről lépésre "
     "visszajátszva, a valódi folyamat pontos beállításaival és véletlenmagjaival.",
     ["Tanítás előtt = véletlen kezdősúlyok / 0 fa", "Epoch = a tanítóadatok egyszeri bejárása",
      "Referencia: 30 éves klimatológia"])

# ------------------------------------------------------------------ before vs after training
st.markdown("## Tanítás előtt és után")
if u_fc is None or u_boot is None or u_h is None:
    st.info("Ehhez a helyszínhez még nem készült el a tanítatlan modellek kiértékelése.")
    st.code(f"python -m src.pipeline untrained --location {loc_key}", language="bash")
else:
    st.markdown(
        "A **tanítás előtti LSTM** ugyanaz a háló, ugyanazokkal a véletlen kezdősúlyokkal, amelyekből a tanítás "
        "indul (azonos véletlenmagok), és ugyanazokat a bemeneteket kapja. A **tanítás előtti XGBoost** még egyetlen "
        "fát sem tartalmaz: minden hónapra ugyanazt az állandó értéket adja, a tanítóévek átlagos eltérését a 30 éves "
        "átlagtól. A **tanítás után** a ténylegesen használt, betanított modell. A skill a 2010–2026-os gördülő "
        "backtestből származik, amelyet a tanítatlan modellekkel is lefuttattunk, pontosan ugyanazokra az "
        "előrejelzésekre.")
    families = [m for m in ("lstm", "xgboost") if f"{m}_untrained" in set(u_fc.model)]
    months = sorted(u_fc.target_month.unique())
    c1, c2 = st.columns([1.2, 1.8], vertical_alignment="bottom")
    family = c1.segmented_control("Modell", families, default=families[0], format_func=model_label,
                                  key="ba_model") or families[0]
    default_m = "2027-08" if "2027-08" in months else months[min(9, len(months) - 1)]
    target = c2.selectbox("Célhónap", months, index=months.index(default_m),
                          format_func=lambda m: month_hu(pd.Period(m, "M")), key="ba_month")
    accent = COLORS_DARK[family]
    sel = u_fc[u_fc.target_month == target].set_index(["model", "variable"])
    boot = u_boot.set_index(["model", "variable"])

    def _boot(model: str, var: str) -> dict:
        return boot.loc[(model, var)].to_dict() if (model, var) in boot.index else {}

    cols = st.columns(4, gap="small")
    for col, var in zip(cols, targets):
        with col:
            st.markdown(before_after_card(
                var, float(sel.loc[(f"{family}_untrained", var), "pred"]), float(sel.loc[(family, var), "pred"]),
                float(sel.loc[("clim_30", var), "pred"]), _boot(f"{family}_untrained", var), _boot(family, var),
                accent), unsafe_allow_html=True)
    issue = pd.Period(u_fc.issue_month.iloc[0], "M")
    h = int((pd.Period(target, "M") - issue).n)
    st.caption(f"Becslés {month_hu(issue)} adataiból, {h} hónapos horizont. Backtest-skill: az 1–18 hónapos "
               "horizontokon együtt, a 30 éves klimatológiához képest; ✓ = szignifikánsan jobb, ↓ = szignifikánsan "
               "rosszabb (95%-os blokk-bootstrap).")
    if family == "xgboost":
        st.caption("Az XGBoost állandó kiindulóértéke önmagában is eltolja a becslést: melegedő éghajlatban a 30 éves "
                   "átlag lemarad, ezért a tanítóévek átlagos eltérése pozitív. A hőmérsékletnél így a skill egy "
                   "része már tanítás előtt megvan; a fák ezt egészítik ki.")
    else:
        st.caption("A tanítás előtti LSTM kimenete kicsi, lényegében véletlen eltérés, ezért a becslése szinte "
                   "pontosan a 30 éves átlag. Amit ezen felül tud, azt a tanítás során tanulta meg.")

    var = st.segmented_control("Változó a grafikonokhoz", targets, default="temp_mean", format_func=VAR_SHORT.get,
                               key="ba_var") or "temp_mean"
    uu = unit(var)
    left, right = st.columns(2)
    with left:
        st.markdown("**A következő 18 hónap: eltérés a 30 éves átlagtól**")
        fig = go.Figure()
        for model, name, style in [(f"{family}_untrained", "Tanítás előtt", dict(color=INK["muted"], width=2, dash="dash")),
                                   (family, "Tanítás után", dict(color=accent, width=3))]:
            s = u_fc[(u_fc.model == model) & (u_fc.variable == var)].sort_values("horizon")
            fig.add_trace(go.Scatter(x=pd.PeriodIndex(s.target_month, freq="M").to_timestamp(), y=s.pred - s.clim_30,
                                     name=name, mode="lines+markers", line=style, marker=dict(size=6),
                                     hovertemplate=f"%{{y:+.2f}} {uu}"))
        fig.add_hline(y=0, line=dict(color=COLORS_DARK["clim_30"], width=1.5, dash="dot"),
                      annotation_text="30 éves klimatológia", annotation_font_color=INK["muted"])
        fig.add_vline(x=pd.Period(target, "M").to_timestamp(), line=dict(color=INK["secondary"], width=1, dash="dash"))
        fig.update_layout(height=380, hovermode="x unified", yaxis_title=f"Becslés − 30 éves átlag ({uu})",
                          xaxis=DATE_AXIS, legend=dict(y=1.1))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with right:
        st.markdown("**Backtest-skill horizontonként (2010–2026)**")
        fig = go.Figure()
        for model, name, style in [(f"{family}_untrained", "Tanítás előtt", dict(color=INK["muted"], width=2, dash="dash")),
                                   (family, "Tanítás után", dict(color=accent, width=3))]:
            s = u_h[(u_h.model == model) & (u_h.variable == var)].sort_values("horizon")
            fig.add_trace(go.Scatter(x=s.horizon, y=s.MAE_skill * 100, name=name, mode="lines+markers",
                                     line=style, marker=dict(size=6)))
        fig.add_hline(y=0, line=dict(color=COLORS_DARK["clim_30"], width=1.5, dash="dot"),
                      annotation_text="30 éves klimatológia", annotation_font_color=INK["muted"])
        fig.update_layout(height=380, hovermode="x unified",
                          xaxis=dict(title="Előrejelzési horizont (hónap)", dtick=1, range=[0.5, 18.5]),
                          yaxis_title="Skill a Klim-30-hoz (%)", legend=dict(y=1.1))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    with st.expander("Összesítő táblázat: backtest-skill tanítás előtt és után (összes horizont)"):
        rows = []
        for v in targets:
            r = {"Változó": var_label(v)}
            for m in ("lstm_untrained", "lstm", "xgboost_untrained", "xgboost"):
                b = _boot(m, v)
                label = f"{model_label(m.replace('_untrained', ''))} – {'előtte' if m.endswith('untrained') else 'utána'}"
                r[label] = (f"{pct(b['skill'])} [{pct(b['ci_low'])}; {pct(b['ci_high'])}]" if b else "–")
            rows.append(r)
        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        st.caption("Szögletes zárójelben a 95%-os blokk-bootstrap intervallum (célévekre vett újramintavételezés).")

# ------------------------------------------------------------------ training replay
st.divider()
st.markdown("## A tanítás lépésről lépésre")
if not summary or curves is None:
    st.info("Ehhez a helyszínhez még nem készült el a tanulási folyamat visszajátszása.")
    st.code(f"python -m src.pipeline learning --location {loc_key}", language="bash")
    st.stop()

EXPERIMENTS = {
    "final_2009": "Végleges beállítás · tanítás 2009-ig · ellenőrzés 2010–2019",
    "final": "Végleges beállítás · tanítás 1999-ig · ellenőrzés 2000–2009",
    "initial": "Kezdeti beállítás · tanítás 1999-ig · ellenőrzés 2000–2009",
}
c1, c2 = st.columns([1.6, 1.4], vertical_alignment="bottom")
exp = c1.selectbox("Kísérlet", [e for e in EXPERIMENTS if e in summary["lstm"]], format_func=EXPERIMENTS.get)
var = c2.segmented_control("Változó", targets, default="temp_mean", format_func=VAR_SHORT.get,
                           key="replay_var") or "temp_mean"
s = summary["lstm"][exp]
best, halt = s["early_stopping_best_epoch"], s["early_stopping_halt_epoch"]
u = unit(var)
inner_start = month_hu(pd.Period(s["inner_split_month"], "M"))

with st.expander("Hogyan zajlik itt a tanítás? (két fázis)", expanded=False):
    st.markdown(f"""
1. **1. fázis – a leállítási pont megkeresése.** A háló a tanítóidőszak régebbi 75%-án tanul, és a legutóbbi 25%-ot
   figyeli (*belső validáció*, itt {inner_start} és a tanítóidőszak vége között). Ha a belső validációs hiba
   {s['patience']} epochon át nem javul, a tanítás leáll, és a legjobb epoch marad meg (**{best}. epoch**).
2. **2. fázis – újratanítás.** Egy új háló ugyanennyi epochig tanul a vágási pontig terjedő **összes** adaton, az
   1. fázisban kihagyott legutóbbi évekkel együtt. Ez a ténylegesen használt modell.

Az alábbi grafikonok szándékosan 120 epochig folytatják az 1. fázist, hogy látszódjon, mi történne korai leállítás
nélkül.
""")

k = st.columns(4)
k[0].markdown(kpi("Tanítás előtt", pct(s["skill_epoch0"][var]), "skill a klimatológiához képest (véletlen súlyok)"),
              unsafe_allow_html=True)
k[1].markdown(kpi(f"1. fázis · {best}. epoch", pct(s["skill_at_best"][var]), "ezt tartja meg a korai leállítás"),
              unsafe_allow_html=True)
k[2].markdown(kpi("2. fázis · újratanítás minden adaton", pct(s["skill_after_refit"][var]),
                  "a ténylegesen használt modell"), unsafe_allow_html=True)
k[3].markdown(kpi("Túltanítva · 120. epoch", pct(s["skill_last_epoch"][var]), "ha nem lenne korai leállítás"),
              unsafe_allow_html=True)
st.markdown("")

# ------------------------------------------------------------------ LSTM curves
st.markdown("### LSTM: hiba és skill tanítás közben")
c = curves[(curves.config == exp) & (curves.phase == "early_stopping")]
r = curves[(curves.config == exp) & (curves.phase == "refit")]
left, right = st.columns(2)
with left:
    fig = go.Figure()
    fig.add_vrect(x0=halt, x1=c.epoch.max(), fillcolor="rgba(255,255,255,0.04)", line_width=0)
    fig.add_trace(go.Scatter(x=c.epoch, y=c.train_loss, name="Tanítóadatok", line=dict(color=INK["muted"], width=1.5)))
    fig.add_trace(go.Scatter(x=c.epoch, y=c.inner_val_loss, name="Belső validáció (korai leállításhoz)",
                             line=dict(color="#9085e9", width=1.8)))
    fig.add_trace(go.Scatter(x=c.epoch, y=c.val_loss, name="Nem látott évek", line=dict(color=COLORS_DARK["lstm"], width=2.5)))
    fig.add_hline(y=s["val_loss_climatology"], line=dict(color=COLORS_DARK["clim_30"], width=1.5, dash="dot"),
                  annotation_text="klimatológia", annotation_font_color=INK["muted"])
    fig.add_vline(x=best, line=dict(color=INK["secondary"], width=1, dash="dash"))
    fig.update_layout(height=380, hovermode="x unified", xaxis_title="Epoch",
                      yaxis_title="Átlagos négyzetes hiba (standardizált anomália)", legend=dict(y=1.18))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
with right:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=c.epoch, y=c[f"val_skill_{var}"] * 100, name="1. fázis (korai leállításos futás)",
                             line=dict(color=INK["muted"], width=2, dash="dash")))
    fig.add_trace(go.Scatter(x=r.epoch, y=r[f"val_skill_{var}"] * 100, name="2. fázis (újratanítás minden adaton)",
                             line=dict(color=COLORS_DARK["lstm"], width=3)))
    fig.add_hline(y=0, line=dict(color=COLORS_DARK["clim_30"], width=1.5, dash="dot"))
    fig.add_vline(x=best, line=dict(color=INK["secondary"], width=1, dash="dash"))
    fig.update_layout(height=380, hovermode="x unified", xaxis_title="Epoch",
                      yaxis_title=f"{VAR_SHORT[var]}: skill a klimatológiához (%)", legend=dict(y=1.18))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
st.caption("A tanítóhiba folyamatosan csökken, mert a háló megjegyzi a tanítóadatokat; a nem látott évek hibája nem. "
           "A szaggatott függőleges vonal a korai leállítás által megtartott epoch, az árnyékolt terület az a tanítás, "
           "amelyet a korai leállítás megakadályozott volna.")

# ------------------------------------------------------------------ snapshots
st.markdown("### Így változnak a becslések tanítás közben")
sv = snaps[(snaps.config == exp) & (snaps.variable == var) & (snaps.horizon == 12)]
p1_epochs = sorted(sv[sv.phase == "early_stopping"].epoch.unique())
# Keys are plain strings: select_slider would read a tuple value as a (start, end) range.
options = [f"early_stopping|{e}" for e in p1_epochs if e <= best] + [f"refit|{best}"] + \
          [f"early_stopping|{e}" for e in p1_epochs if e > best]


def _parse(key: str) -> tuple[str, int]:
    phase, e = key.split("|")
    return phase, int(e)


def _label(key: str) -> str:
    phase, e = _parse(key)
    if phase == "refit":
        return f"újratanítás ({e} epoch)"
    return "tanítás előtt" if e == 0 else f"{e}. epoch"


choice_key = st.select_slider("Tanítási szakasz", options=options, value=f"refit|{best}", format_func=_label)
choice = _parse(choice_key)
d = sv[(sv.phase == choice[0]) & (sv.epoch == choice[1])]
t = pd.PeriodIndex(d.target_month, freq="M").to_timestamp()
skill = 1 - (d.pred - d.obs).abs().mean() / (d.clim_30 - d.obs).abs().mean()
fig = go.Figure()
fig.add_hline(y=0, line=dict(color=COLORS_DARK["clim_30"], width=2), annotation_text="30 éves klimatológia",
              annotation_position="bottom left", annotation_font_color=INK["muted"])
fig.add_trace(go.Scatter(x=t, y=d.obs - d.clim_30, name="Megfigyelt eltérés", mode="lines",
                         line=dict(color=INK["muted"], width=1.2)))
fig.add_trace(go.Scatter(x=t, y=d.pred - d.clim_30, name="Az LSTM becsült eltérése", mode="lines",
                         line=dict(color=COLORS_DARK["lstm"], width=3)))
fig.update_layout(height=380, hovermode="x unified", yaxis_title=f"Eltérés a 30 éves klimatológiától ({u})",
                  xaxis=DATE_AXIS)
st.markdown(f"**{_label(choice_key)}** · 12 hónapos becslések · skill: **{pct(skill)}** · átlagos eltolás: "
            f"**{num((d.pred - d.clim_30).mean(), 2, sign=True)} {u}** "
            f"(a megfigyelt átlagos eltérés {num((d.obs - d.clim_30).mean(), 2, sign=True)} {u})")
st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
st.caption("Minden becslés 12 hónappal a célhónap előtt készült. Ha a zöld vonal a nullánál fut, a modell "
           "egyszerűen a 30 éves klimatológiát ismétli.")

# ------------------------------------------------------------------ XGBoost
st.markdown("### XGBoost: skill fánként")
xs = summary["xgboost"][exp][var]
kc = xchecks[(xchecks.config == exp) & (xchecks.variable == var)]
k1, k2 = kc[kc.phase == "early_stopping"].sort_values("trees"), kc[kc.phase == "refit"].sort_values("trees")
fig = go.Figure()
fig.add_trace(go.Scatter(x=k1.trees.clip(lower=0.5), y=k1.val_skill * 100, mode="lines+markers",
                         name="1. fázis (korai leállításos futás)", line=dict(color=INK["muted"], width=2, dash="dash")))
fig.add_trace(go.Scatter(x=k2.trees.clip(lower=0.5), y=k2.val_skill * 100, mode="lines+markers",
                         name="2. fázis (újratanítás minden adaton)", line=dict(color=COLORS_DARK["xgboost"], width=3)))
fig.add_hline(y=0, line=dict(color=COLORS_DARK["clim_30"], width=1.5, dash="dot"))
fig.add_vline(x=max(xs["early_stopping_best_trees"], 0.5), line=dict(color=INK["secondary"], width=1, dash="dash"))
fig.update_layout(height=360, hovermode="x unified",
                  xaxis=dict(type="log", title="Fák száma (a 0 a 0,5-nél látható)"),
                  yaxis_title=f"{VAR_SHORT[var]}: skill a klimatológiához (%)", legend=dict(y=1.15))
st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
st.caption(f"A korai leállítás {xs['early_stopping_best_trees']} fát tartott meg (a tanítás "
           f"{xs['early_stopping_halt_trees']} fánál állt le). 800 fával a skill {pct(xs['skill_at_max_trees'])} "
           "lenne. Az XGBoost a tanítóévek átlagos anomáliájából indul, nem pontosan a klimatológiából.")
