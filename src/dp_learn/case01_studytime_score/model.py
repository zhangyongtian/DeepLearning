from __future__ import annotations

import numpy as np

from .params import LinearParams


def forward(x: np.ndarray, params: LinearParams) -> np.ndarray:
    x = np.asarray(x, dtype=np.float64).reshape(-1)
    return params.w * x + params.b
