"""Shared visual identity: model colours (validated categorical palette), labels and markers.

Palette: fixed categorical order, validated for colour-vision deficiency (adjacent-pair
CVD ΔE >= 8.4) in light and dark mode. Light steps are used for print figures, dark steps
for the dashboard. Model identity never relies on colour alone (legend + marker shapes).
"""
from __future__ import annotations

MODEL_ORDER = ["clim_30", "xgboost", "lstm", "trend_30", "clim_all"]

COLORS_LIGHT = {"clim_30": "#2a78d6", "xgboost": "#eb6834", "lstm": "#1baf7a",
                "trend_30": "#eda100", "clim_all": "#e87ba4"}
COLORS_DARK = {"clim_30": "#3987e5", "xgboost": "#d95926", "lstm": "#199e70",
               "trend_30": "#c98500", "clim_all": "#d55181"}
MARKERS = {"clim_30": "o", "xgboost": "s", "lstm": "^", "trend_30": "D", "clim_all": "v"}

INK_LIGHT = {"primary": "#0b0b0b", "secondary": "#52514e", "muted": "#898781",
             "grid": "#e1e0d9", "axis": "#c3c2b7", "surface": "#ffffff"}
INK_DARK = {"primary": "#f0efec", "secondary": "#c3c2b7", "muted": "#898781",
            "grid": "#2c2c2a", "axis": "#383835", "surface": "#0f1117"}

MODEL_LABEL_HU = {"clim_30": "Klimatológia (utolsó 30 év)", "xgboost": "XGBoost", "lstm": "LSTM",
                  "trend_30": "Lineáris trend (30 év)", "clim_all": "Klimatológia (összes év)"}
MODEL_LABEL_EN = {"clim_30": "Climatology (last 30 yr)", "xgboost": "XGBoost", "lstm": "LSTM",
                  "trend_30": "Linear trend (30 yr)", "clim_all": "Climatology (all years)"}

VAR_LABEL_HU = {"temp_mean": ("Havi középhőmérséklet", "°C"),
                "precip_total": ("Havi csapadékösszeg", "mm"),
                "wind_mean": ("Havi átlagos szélsebesség", "km/h"),
                "sunshine_total": ("Havi napfénytartam", "óra")}
VAR_LABEL_EN = {"temp_mean": ("Average temperature", "°C"),
                "precip_total": ("Total precipitation", "mm"),
                "wind_mean": ("Average wind speed", "km/h"),
                "sunshine_total": ("Total sunshine duration", "h")}

MONTHS_HU = ["jan.", "febr.", "márc.", "ápr.", "máj.", "jún.", "júl.", "aug.", "szept.", "okt.", "nov.", "dec."]
MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_HU_FULL = ["január", "február", "március", "április", "május", "június", "július", "augusztus",
                  "szeptember", "október", "november", "december"]
