from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from .params import LinearParams


@dataclass(frozen=True)
class LinearGrads:
    dw: float
    db: float


def mse_gradients(x: np.ndarray, y_true: np.ndarray, params: LinearParams) -> LinearGrads:
    x = np.asarray(x, dtype=np.float64).reshape(-1)
    y_true = np.asarray(y_true, dtype=np.float64).reshape(-1)
    if x.shape != y_true.shape:
        raise ValueError(f"shape mismatch: x={x.shape}, y_true={y_true.shape}")

    n = float(x.shape[0])
    y_pred = params.w * x + params.b
    diff = y_pred - y_true

    dw = float((2.0 / n) * np.sum(diff * x))
    db = float((2.0 / n) * np.sum(diff))
    return LinearGrads(dw=dw, db=db)
