"""The early-stopping replay must reproduce the real training procedure."""
from __future__ import annotations

from src.evaluation.learning_process import early_stopping_point


def test_never_keeps_untrained_state():
    # Index 0 (before training) has the lowest error, but the real code only selects from step 1 on.
    curve = [1.0, 1.2, 1.1, 1.3, 1.4, 1.5]
    best, stop = early_stopping_point(curve, patience=3)
    assert best == 2 and stop == 5


def test_patience_and_min_delta():
    curve = [2.0, 1.5, 1.4, 1.399995, 1.45, 1.46, 1.47]
    assert early_stopping_point(curve, patience=3, min_delta=1e-5) == (2, 5)   # tiny gain ignored (LSTM rule)
    assert early_stopping_point(curve, patience=3, min_delta=0.0) == (3, 6)    # any gain counts (XGBoost rule)


def test_never_triggered_returns_last_step():
    curve = [3.0, 2.5, 2.0, 1.5]
    assert early_stopping_point(curve, patience=2) == (3, 3)
