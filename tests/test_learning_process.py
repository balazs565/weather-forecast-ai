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


# --------------------------------------------------------------------------- untrained models
def test_untrained_lstm_is_the_seeded_initial_state(builder, small_lstm_cfg):
    import numpy as np
    import torch

    from src.evaluation.untrained import untrained_lstm_like
    from src.models.lstm_model import LSTMForecaster, _set_seed
    from tests.conftest import TARGETS

    cutoff = builder.index_of("2000-12")
    lstm = LSTMForecaster(12, 16, small_lstm_cfg, TARGETS, 18).fit(builder, builder.first_valid_issue(), cutoff)
    trained_state = {k: v.clone() for k, v in lstm.nets[0].state_dict().items()}
    un = untrained_lstm_like(lstm)
    _set_seed(small_lstm_cfg["ensemble_seeds"][0])
    fresh = lstm._new_net(len(lstm.channel_names), len(lstm.scaler["s_mean"]))
    assert all(torch.equal(a, b) for a, b in zip(un.nets[0].state_dict().values(), fresh.state_dict().values()))
    # The trained model itself is left untouched and differs from its starting point.
    assert all(torch.equal(a, trained_state[k]) for k, a in lstm.nets[0].state_dict().items())
    assert any(not torch.equal(a, b) for a, b in zip(lstm.nets[0].state_dict().values(), fresh.state_dict().values()))
    p = un.predict(builder, np.arange(cutoff, cutoff + 3), list(range(1, 19)))
    assert len(p) == 3 * 18 * 4 and p.pred.notna().all()


def test_zero_tree_xgboost_is_the_mean_training_anomaly(builder, xgb_fixed):
    import numpy as np

    from src.evaluation.untrained import ZeroTreeXGB
    from src.models.xgb_model import XGBForecaster, training_rows

    H = list(range(1, 19))
    cutoff, first = builder.index_of("2000-12"), builder.first_valid_issue()
    m = XGBForecaster("temp_mean", 12, {"max_depth": 2, "min_child_weight": 5, "reg_lambda": 1.0}, xgb_fixed, 7)
    m.fit(builder, first, cutoff, H)
    zero = ZeroTreeXGB.from_trained(m)
    _, meta = training_rows(builder, "temp_mean", 12, first, cutoff, H)
    assert abs(zero.base_score - meta.z.mean()) < 1e-5
    p = zero.predict(builder, np.arange(cutoff, cutoff + 3), H)
    np.testing.assert_allclose((p.pred - p.clim_30) / p.std30, zero.base_score, rtol=1e-5)
    assert set(p.model) == {"xgboost_untrained"}
