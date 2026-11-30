"""Streamlit entry point.  Run with:  streamlit run app.py"""
from __future__ import annotations

import streamlit as st

st.set_page_config(page_title="Hosszú távú havi időjárásbecslő", page_icon="🌦️", layout="wide",
                   initial_sidebar_state="auto")

from src.visualization.dashboard import inject_css, location_picker, register_plotly_theme  # noqa: E402

inject_css()
register_plotly_theme()

pages = [
    st.Page("app_pages/forecast.py", title="Becslés", icon=":material/insights:", default=True),
    st.Page("app_pages/timeline.py", title="Idővonal", icon=":material/timeline:"),
    st.Page("app_pages/history.py", title="Történeti adatok", icon=":material/history:"),
    st.Page("app_pages/evaluation.py", title="Modellértékelés", icon=":material/query_stats:"),
    st.Page("app_pages/learning.py", title="Hogyan tanult?", icon=":material/school:"),
    st.Page("app_pages/about.py", title="Módszertan", icon=":material/menu_book:"),
]
nav = st.navigation(pages, position="top")

with st.sidebar:
    st.markdown("### 🌦️ Havi időjárásbecslő")
    st.caption("Gépi tanulás és klimatológia a havi viszonyok becslésére, 1–18 hónapra előre.")
    st.session_state["active_location"] = location_picker()
    st.divider()
    st.caption(
        "**Ez nem időjárás-előrejelzés.** A becslések a várható havi viszonyokat és azok bizonytalanságát írják le "
        "a historikus adatok alapján (ERA5-reanalízis, 1950-től napjainkig). Egy adott hónap időjárása egy évvel "
        "előre nem jelezhető nagy biztonsággal.")

nav.run()
