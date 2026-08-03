from __future__ import annotations

import numpy as np


def mse(y_pred: np.ndarray, y_true: np.ndarray) -> float:
    y_pred = np.asarray(y_pred, dtype=np.float64).reshape(-1)
    y_true = np.asarray(y_true, dtype=np.float64).reshape(-1)
    if y_pred.shape != y_true.shape:
        raise ValueError(f"shape mismatch: y_pred={y_pred.shape}, y_true={y_true.shape}")
    diff = y_pred - y_true
    return float(np.mean(diff * diff))
