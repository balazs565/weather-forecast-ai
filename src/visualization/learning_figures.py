"""Figures of the learning process (Hungarian labels, 300 dpi).

Colour convention (consistent with the other figures): the 30-year climatology reference is
always blue, the LSTM aqua, XGBoost orange; the *initial* configuration is drawn as a grey
dashed line so it never borrows a model colour. Training error is a thin grey line.
"""
from __future__ import annotations

import json
import logging

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from src.config import location_dirs  # noqa: E402
from src.visualization.figures import _hu, _num, _save, _setup  # noqa: E402
from src.visualization.style import COLORS_LIGHT, INK_LIGHT, VAR_LABEL_HU  # noqa: E402

log = logging.getLogger(__name__)
TARGETS = ["temp_mean", "precip_total", "wind_mean", "sunshine_total"]
INNER_VAL = "#6250d6"  # violet: the inner validation set used for early stopping
CONFIG_LABEL = {"initial": "Kezdeti beállítás", "final": "Végleges beállítás"}


def _short(var: str) -> str:
    return VAR_LABEL_HU[var][0].replace("Havi ", "").capitalize()


def fig_lstm_curves(curves: pd.DataFrame, summary: dict, out) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.6), sharey=True)
    for ax, label in zip(axes, ["initial", "final"]):
        c = curves[(curves.config == label) & (curves.phase == "early_stopping")]
        s = summary["lstm"][label]
        best, halt = s["early_stopping_best_epoch"], s["early_stopping_halt_epoch"]
        ax.axvspan(halt, c.epoch.max(), color=INK_LIGHT["grid"], alpha=0.5, lw=0,
                   label="a korai leállítás után (csak szemléltetés)")
        ax.plot(c.epoch, c.train_loss, color=INK_LIGHT["muted"], lw=1.1, label="tanítóhalmaz")
        ax.plot(c.epoch, c.inner_val_loss, color=INNER_VAL, lw=1.4, label="belső validáció (korai leállításhoz)")
        ax.plot(c.epoch, c.val_loss, color=COLORS_LIGHT["lstm"], lw=2.0, label="validáció 2000–2009")
        ax.axhline(s["val_loss_climatology"], color=COLORS_LIGHT["clim_30"], lw=1.2, ls=":",
                   label="Klim-30 (nincs anomália) a validáción")
        ax.axvline(best, color=INK_LIGHT["primary"], lw=1.0, ls="--")
        ax.annotate(f"megtartott állapot: {best}. epoch", xy=(best, 0.98), xycoords=("data", "axes fraction"),
                    xytext=(5, 0), textcoords="offset points", fontsize=7, color=INK_LIGHT["secondary"], va="top",
                    bbox={"boxstyle": "round,pad=0.2", "fc": "white", "ec": "none", "alpha": 0.85})
        ax.set_title(f"{CONFIG_LABEL[label]}: tanulási ráta {_num(s['learning_rate'], 4).rstrip('0')}, "
                     f"rejtett méret {s['hidden']}", loc="left", fontsize=9)
        ax.set_xlabel("Epoch (a teljes tanítóhalmaz egyszeri bejárása)")
        _hu(ax)
    axes[0].set_ylabel("Átlagos négyzetes hiba\n(standardizált anomália)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.12), fontsize=7.5)
    fig.suptitle("Az LSTM tanulási görbéi: a tanítóhiba folyamatosan csökken, a validációs hiba nem",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "13_lstm_tanulasi_gorbek.png")


def fig_lstm_skill(curves: pd.DataFrame, summary: dict, out) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.2), sharex=True)
    for ax, var in zip(axes.flat, TARGETS):
        for label, color, ls in [("initial", INK_LIGHT["muted"], "--"), ("final", COLORS_LIGHT["lstm"], "-")]:
            c = curves[(curves.config == label) & (curves.phase == "early_stopping")]
            y = c[f"val_skill_{var}"] * 100
            ax.plot(c.epoch, y, color=color, ls=ls, lw=1.6, label=CONFIG_LABEL[label])
            best = summary["lstm"][label]["early_stopping_best_epoch"]
            ax.plot([best], [y.iloc[best]], marker="o", ms=6, color=color, mec="white", mew=1.5)
            refit = summary["lstm"][label]["skill_after_refit"][var] * 100
            ax.plot([best], [refit], marker="*", ms=10, color=color, mec="white", mew=1.0)
        ax.axhline(0, color=COLORS_LIGHT["clim_30"], lw=1.0, ls=":")
        ax.set_title(_short(var), loc="left")
        ax.set_ylabel("Skill a Klim-30-hoz (%)")
        _hu(ax)
    for ax in axes[1]:
        ax.set_xlabel("Epoch")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.04))
    fig.suptitle("Az LSTM validációs skillje a tanítás során (pont: korai leállítás, csillag: újratanítás után)",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "14_lstm_skill_epochonkent.png")


def fig_xgb(curves: pd.DataFrame, checks: pd.DataFrame, summary: dict, out) -> None:
    fig, axes = plt.subplots(2, 4, figsize=(10.4, 5.0), sharex=True)
    for j, var in enumerate(TARGETS):
        top, bottom = axes[0, j], axes[1, j]
        for label, color, ls in [("initial", INK_LIGHT["muted"], "--"), ("final", COLORS_LIGHT["xgboost"], "-")]:
            c = curves[(curves.config == label) & (curves.variable == var) & (curves.phase == "early_stopping")]
            s = summary["xgboost"][label][var]
            top.plot(c.trees, c.train_rmse, color=color, ls=ls, lw=0.8, alpha=0.6)
            top.plot(c.trees, c.val_rmse, color=color, ls=ls, lw=1.8, label=f"{CONFIG_LABEL[label]} – validáció")
            b = s["early_stopping_best_trees"]
            top.plot([b], [c.val_rmse.iloc[b]], marker="o", ms=6, color=color, mec="white", mew=1.5)
            k = checks[(checks.config == label) & (checks.variable == var)
                       & (checks.phase == "early_stopping")].sort_values("trees")
            bottom.plot(k.trees, k.val_skill * 100, color=color, ls=ls, lw=1.6, marker="o", ms=3,
                        label=CONFIG_LABEL[label])
            kb = k[k.is_early_stopping_choice]
            bottom.plot(kb.trees, kb.val_skill * 100, marker="o", ms=7, color=color, mec="white", mew=1.5, ls="none")
            bottom.plot([s["early_stopping_best_trees"]], [s["skill_after_refit"] * 100], marker="*", ms=11,
                        color=color, mec="white", mew=1.0, ls="none")
        top.axhline(summary["xgboost"]["final"][var]["val_rmse_climatology"], color=COLORS_LIGHT["clim_30"],
                    lw=1.0, ls=":", label="Klim-30 (nincs anomália)")
        bottom.axhline(0, color=COLORS_LIGHT["clim_30"], lw=1.0, ls=":")
        top.set_title(_short(var), loc="left")
        for ax in (top, bottom):
            ax.set_xscale("symlog", linthresh=1)
            ax.set_xlim(0, 800)
            _hu(ax)
        bottom.set_xlabel("Fák száma (logaritmikus)")
    axes[0, 0].set_ylabel("RMSE (standardizált anomália)\nvékony: tanító, vastag: validáció")
    axes[1, 0].set_ylabel("Validációs skill a Klim-30-hoz (%)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.05), fontsize=8)
    fig.suptitle("Az XGBoost tanulása fánként (pont: korai leállítás, csillag: újratanítás a teljes adaton)",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "15_xgb_tanulasi_gorbek.png")


def fig_two_phases(curves: pd.DataFrame, snaps: pd.DataFrame, summary: dict, out, label: str = "final_2009") -> None:
    """Phase 1 (early stopping, recent years held out) vs phase 2 (refit on all data): temperature."""
    s = summary["lstm"][label]
    c1 = curves[(curves.config == label) & (curves.phase == "early_stopping") & (curves.epoch <= 60)]
    c2 = curves[(curves.config == label) & (curves.phase == "refit")]
    sub = snaps[(snaps.config == label) & (snaps.variable == "temp_mean") & (snaps.horizon == 12)
                & (snaps.phase == "early_stopping") & (snaps.epoch == 0)]
    obs_offset = float((sub.obs - sub.clim_30).mean())
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 3.5))
    a1.plot(c1.epoch, c1.val_skill_temp_mean * 100, color=INK_LIGHT["muted"], ls="--", lw=1.6,
            label=f"1. fázis: tanítás {s['inner_split_month'][:4]}-ig (a legutóbbi évek nélkül)")
    a1.plot(c2.epoch, c2.val_skill_temp_mean * 100, color=COLORS_LIGHT["lstm"], lw=2.2,
            label="2. fázis: újratanítás minden adattal 2009-ig")
    a1.axhline(0, color=COLORS_LIGHT["clim_30"], lw=1.0, ls=":")
    a1.axvline(s["early_stopping_best_epoch"], color=INK_LIGHT["primary"], lw=0.9, ls="--")
    a1.set_xlabel("Epoch")
    a1.set_ylabel("Hőmérséklet-skill 2010–2019 (%)")
    a1.set_title("Skill a Klim-30-hoz képest", loc="left")
    a2.plot(c1.epoch, c1.val_mean_offset_temp, color=INK_LIGHT["muted"], ls="--", lw=1.6)
    a2.plot(c2.epoch, c2.val_mean_offset_temp, color=COLORS_LIGHT["lstm"], lw=2.2)
    a2.axhline(obs_offset, color=INK_LIGHT["primary"], lw=1.0,
               label=f"megfigyelt átlagos eltérés ({_num(obs_offset)} °C)")
    a2.axhline(0, color=COLORS_LIGHT["clim_30"], lw=1.0, ls=":", label="Klim-30")
    a2.set_xlabel("Epoch")
    a2.set_ylabel("Becslés − Klim-30, átlag (°C)")
    a2.set_title("A becslések átlagos eltolódása", loc="left")
    for ax in (a1, a2):
        _hu(ax)
    h1, l1 = a1.get_legend_handles_labels()
    h2, l2 = a2.get_legend_handles_labels()
    fig.legend(h1 + h2, l1 + l2, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.14), fontsize=7.5)
    fig.suptitle("Hol tanulja meg az LSTM a felmelegedést? Végleges modell, tanítás 2009-ig, ellenőrzés 2010–2019",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "16_lstm_ket_fazis.png")


def fig_snapshots(snaps: pd.DataFrame, summary: dict, out, label: str = "final_2009", var: str = "temp_mean",
                  h: int = 12) -> None:
    """Forecast anomalies (forecast − Klim-30) at four stages of training vs the observed anomalies."""
    s = summary["lstm"][label]
    best = s["early_stopping_best_epoch"]
    sub = snaps[(snaps.config == label) & (snaps.variable == var) & (snaps.horizon == h)]
    last = int(sub[sub.phase == "early_stopping"].epoch.max())
    stages = [("early_stopping", 0, "tanítás előtt (véletlen súlyok)"),
              ("early_stopping", best, f"1. fázis, {best}. epoch (korai leállítás)"),
              ("refit", best, "2. fázis: újratanítva minden adattal (végleges modell)"),
              ("early_stopping", last, f"túltanítva: {last}. epoch, leállítás nélkül")]
    unit = VAR_LABEL_HU[var][1]
    fig, axes = plt.subplots(2, 2, figsize=(8.6, 5.4), sharex=True, sharey=True)
    for ax, (phase, e, title) in zip(axes.flat, stages):
        d = sub[(sub.phase == phase) & (sub.epoch == e)]
        t = pd.PeriodIndex(d.target_month, freq="M").to_timestamp()
        skill = 1 - np.abs(d.pred - d.obs).mean() / np.abs(d.clim_30 - d.obs).mean()
        ax.axhline(0, color=COLORS_LIGHT["clim_30"], lw=1.2, label="Klim-30 (nulla eltérés)")
        ax.plot(t, d.obs - d.clim_30, color=INK_LIGHT["muted"], lw=0.8, label="megfigyelt eltérés (ERA5)")
        ax.plot(t, d.pred - d.clim_30, color=COLORS_LIGHT["lstm"], lw=1.8, label="LSTM-becslés eltérése")
        ax.set_title(f"{title}\nskill: {_num(skill * 100, 1)}%, átlagos eltolás: "
                     f"{_num(float((d.pred - d.clim_30).mean()))} {unit}", loc="left", fontsize=8.3)
        _hu(ax)
    for ax in axes[:, 0]:
        ax.set_ylabel(f"Eltérés a Klim-30-tól ({unit})")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.04))
    fig.suptitle(f"Az LSTM {h} hónapos hőmérséklet-becslései a tanítás négy pontján (ellenőrzés 2010–2019)",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout()
    _save(fig, out / "17_lstm_pillanatkepek.png")


def make_learning_figures(location_key: str) -> None:
    _setup()
    dirs = location_dirs(location_key)
    res, out = dirs["results"], dirs["figures"]
    summary = json.loads((res / "learning_summary.json").read_text("utf-8"))
    lc = pd.read_csv(res / "learning_lstm_curves.csv")
    snaps = pd.read_csv(res / "learning_lstm_snapshots.csv")
    xc = pd.read_csv(res / "learning_xgb_curves.csv")
    xk = pd.read_csv(res / "learning_xgb_checkpoints.csv")
    fig_lstm_curves(lc, summary, out)
    fig_lstm_skill(lc, summary, out)
    fig_xgb(xc, xk, summary, out)
    fig_two_phases(lc, snaps, summary, out)
    fig_snapshots(snaps, summary, out)
