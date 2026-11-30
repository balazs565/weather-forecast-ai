"""Model C: LSTM direct multi-horizon forecaster (PyTorch).

Architecture
------------
input sequence [window x C]  -> 2-layer LSTM (hidden 64/128, dropout 0.2 between layers)
last hidden state  ⊕  static trend vector (ReLU-projected)
-> dropout -> FC(128) -> ReLU -> dropout -> FC(H*T)
output: standardized anomalies for H = 18 horizons x T = 4 targets (direct, non-recursive)

Training: masked MSE (targets not yet observed at the cutoff are masked), Adam, gradient
clipping, early stopping on a chronological inner validation split, small seed ensemble.
"""
from __future__ import annotations

import copy
import logging
import time

import numpy as np
import pandas as pd
import torch
from torch import nn

from src.features.build import FeatureBuilder
from src.models.constraints import enforce_limits

log = logging.getLogger(__name__)


class LSTMNet(nn.Module):
    def __init__(self, n_channels: int, n_static: int, hidden: int, num_layers: int, dropout: float,
                 horizons: int, n_targets: int):
        super().__init__()
        self.horizons, self.n_targets = horizons, n_targets
        self.lstm = nn.LSTM(n_channels, hidden, num_layers=num_layers, batch_first=True,
                            dropout=dropout if num_layers > 1 else 0.0)
        self.static = nn.Sequential(nn.Linear(n_static, 32), nn.ReLU())
        self.head = nn.Sequential(nn.Dropout(dropout), nn.Linear(hidden + 32, 128), nn.ReLU(),
                                  nn.Dropout(dropout), nn.Linear(128, horizons * n_targets))

    def forward(self, x: torch.Tensor, s: torch.Tensor) -> torch.Tensor:
        out, _ = self.lstm(x)
        z = torch.cat([out[:, -1, :], self.static(s)], dim=1)
        return self.head(z).view(-1, self.horizons, self.n_targets)


def _set_seed(seed: int) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)


def masked_mse(pred: torch.Tensor, target: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
    diff = (pred - target) ** 2 * mask
    return diff.sum() / mask.sum().clamp(min=1.0)


class LSTMForecaster:
    def __init__(self, window: int, hidden: int, cfg: dict, targets: list[str], max_horizon: int = 18):
        self.window, self.hidden, self.cfg = window, hidden, dict(cfg)
        self.targets, self.max_horizon = list(targets), max_horizon
        self.nets: list[LSTMNet] = []
        self.scaler: dict[str, np.ndarray] = {}
        self.channel_names: list[str] = []
        self.best_epochs: list[int] = []
        self.trained_cutoff: int | None = None
        self.history: list[dict] = []

    # ----------------------------------------------------------------- data prep
    def _arrays(self, fb: FeatureBuilder, issues: np.ndarray, cutoff: int | None) -> dict:
        arr = fb.lstm_arrays(issues, self.window)
        if cutoff is not None:
            tgt = issues[:, None] + np.arange(1, self.max_horizon + 1)[None, :]
            arr["mask"] = arr["mask"] & (tgt[:, :, None] <= cutoff)
        return arr

    def _fit_scaler(self, X: np.ndarray, S: np.ndarray) -> None:
        flat = X.reshape(-1, X.shape[-1])
        self.scaler = {"x_mean": flat.mean(0), "x_std": flat.std(0) + 1e-6,
                       "s_mean": S.mean(0), "s_std": S.std(0) + 1e-6}

    def _scale(self, X: np.ndarray, S: np.ndarray) -> tuple[torch.Tensor, torch.Tensor]:
        sc = self.scaler
        Xs = (X - sc["x_mean"]) / sc["x_std"]
        Ss = (S - sc["s_mean"]) / sc["s_std"]
        return torch.tensor(Xs, dtype=torch.float32), torch.tensor(Ss, dtype=torch.float32)

    def _new_net(self, n_channels: int, n_static: int) -> LSTMNet:
        c = self.cfg
        return LSTMNet(n_channels, n_static, self.hidden, c["num_layers"], c["dropout"],
                       self.max_horizon, len(self.targets))

    def _train_one(self, seed: int, tr: tuple, va: tuple | None, epochs: int) -> tuple[LSTMNet, int, list]:
        c = self.cfg
        _set_seed(seed)
        Xtr, Str, Ytr, Mtr = tr
        net = self._new_net(Xtr.shape[-1], Str.shape[-1])
        opt = torch.optim.Adam(net.parameters(), lr=c["learning_rate"], weight_decay=c["weight_decay"])
        gen = torch.Generator().manual_seed(seed)
        best_loss, best_state, best_epoch, bad, hist = np.inf, None, epochs, 0, []
        n = len(Xtr)
        for epoch in range(1, epochs + 1):
            net.train()
            perm = torch.randperm(n, generator=gen)
            tot = 0.0
            for b in range(0, n, c["batch_size"]):
                idx = perm[b:b + c["batch_size"]]
                opt.zero_grad()
                loss = masked_mse(net(Xtr[idx], Str[idx]), Ytr[idx], Mtr[idx])
                loss.backward()
                nn.utils.clip_grad_norm_(net.parameters(), c["grad_clip"])
                opt.step()
                tot += loss.detach().item() * len(idx)
            rec = {"epoch": epoch, "train_loss": tot / n}
            if va is not None:
                net.eval()
                with torch.no_grad():
                    vloss = float(masked_mse(net(va[0], va[1]), va[2], va[3]))
                rec["val_loss"] = vloss
                if vloss < best_loss - 1e-5:
                    best_loss, best_state, best_epoch, bad = vloss, copy.deepcopy(net.state_dict()), epoch, 0
                else:
                    bad += 1
                    if bad >= c["patience"]:
                        hist.append(rec)
                        break
            hist.append(rec)
        if va is not None and best_state is not None:
            net.load_state_dict(best_state)
        return net, best_epoch, hist

    # ----------------------------------------------------------------- public API
    def fit(self, fb: FeatureBuilder, first_issue: int, cutoff: int) -> "LSTMForecaster":
        c = self.cfg
        torch.set_num_threads(c.get("num_threads", 4))
        torch.use_deterministic_algorithms(True)
        t0 = time.time()
        issues = np.arange(first_issue, cutoff)
        split = first_issue + int((1 - c["inner_validation_fraction"]) * (cutoff - first_issue))
        tr_issues, va_issues = issues[issues < split], issues[issues >= split]
        a_tr = self._arrays(fb, tr_issues, cutoff=split)
        a_va = self._arrays(fb, va_issues, cutoff=cutoff)
        self._fit_scaler(a_tr["X"], a_tr["static"])
        tr = (*self._scale(a_tr["X"], a_tr["static"]), torch.tensor(a_tr["Y"]), torch.tensor(a_tr["mask"], dtype=torch.float32))
        va = (*self._scale(a_va["X"], a_va["static"]), torch.tensor(a_va["Y"]), torch.tensor(a_va["mask"], dtype=torch.float32))

        self.nets, self.best_epochs, self.history = [], [], []
        refit = c.get("refit_full", True)
        a_all = self._arrays(fb, issues, cutoff=cutoff) if refit else None
        for seed in c["ensemble_seeds"]:
            net, best_epoch, hist = self._train_one(seed, tr, va, c["max_epochs"])
            self.history.append({"seed": seed, "phase": "early_stopping", "history": hist})
            if refit:
                # Retrain on all data up to the cutoff for the early-stopped number of epochs,
                # so the most recent years (most relevant under a warming trend) are used too.
                self._fit_scaler(a_all["X"], a_all["static"])
                full = (*self._scale(a_all["X"], a_all["static"]), torch.tensor(a_all["Y"]),
                        torch.tensor(a_all["mask"], dtype=torch.float32))
                net, _, hist2 = self._train_one(seed, full, None, best_epoch)
                self.history.append({"seed": seed, "phase": "refit", "history": hist2})
            self.nets.append(net)
            self.best_epochs.append(best_epoch)
        self.channel_names = a_tr["channel_names"]
        self.trained_cutoff = cutoff
        log.info("LSTM(window=%d, hidden=%d) cutoff=%s trained in %.1fs, best epochs %s",
                 self.window, self.hidden, fb.period(cutoff), time.time() - t0, self.best_epochs)
        return self

    def predict_z(self, fb: FeatureBuilder, issues: np.ndarray) -> tuple[np.ndarray, dict]:
        arr = self._arrays(fb, np.asarray(issues), cutoff=None)
        if arr["channel_names"] != self.channel_names:
            raise ValueError("Sequence channels differ from those used in training")
        X, S = self._scale(arr["X"], arr["static"])
        preds = []
        for net in self.nets:
            net.eval()
            with torch.no_grad():
                preds.append(net(X, S).numpy())
        return np.mean(preds, axis=0), arr

    def predict(self, fb: FeatureBuilder, issues: np.ndarray, horizons: list[int]) -> pd.DataFrame:
        issues = np.asarray(issues)
        z_hat, arr = self.predict_z(fb, issues)
        rows = []
        for k, var in enumerate(self.targets):
            for h in horizons:
                tgt = issues + h
                pred = arr["clim30"][:, h - 1, k] + z_hat[:, h - 1, k] * arr["std30"][:, h - 1, k]
                daylight = fb.max_daylight(tgt) if var == "sunshine_total" else None
                rows.append(pd.DataFrame({
                    "issue_index": issues, "target_index": tgt, "horizon": h, "variable": var,
                    "model": "lstm", "pred": enforce_limits(var, pred, daylight),
                    "obs": fb.observed(var, tgt), "std30": arr["std30"][:, h - 1, k],
                    "clim_30": arr["clim30"][:, h - 1, k],
                }))
        return pd.concat(rows, ignore_index=True)

    def save(self, path) -> None:
        torch.save({"window": self.window, "hidden": self.hidden, "cfg": self.cfg, "targets": self.targets,
                    "max_horizon": self.max_horizon, "scaler": self.scaler, "channel_names": self.channel_names,
                    "best_epochs": self.best_epochs, "trained_cutoff": self.trained_cutoff,
                    "n_static": int(len(self.scaler["s_mean"])),
                    "state_dicts": [n.state_dict() for n in self.nets]}, path)

    @classmethod
    def load(cls, path) -> "LSTMForecaster":
        d = torch.load(path, weights_only=False)
        obj = cls(d["window"], d["hidden"], d["cfg"], d["targets"], d["max_horizon"])
        obj.scaler, obj.channel_names = d["scaler"], d["channel_names"]
        obj.best_epochs, obj.trained_cutoff = d["best_epochs"], d["trained_cutoff"]
        for sd in d["state_dicts"]:
            net = obj._new_net(len(obj.channel_names), d["n_static"])
            net.load_state_dict(sd)
            net.eval()
            obj.nets.append(net)
        return obj
