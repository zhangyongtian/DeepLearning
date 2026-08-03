from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple

import numpy as np
import pandas as pd


def make_toy_data(n: int = 50, seed: int = 7) -> Tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    x = rng.uniform(0.0, 10.0, size=n)
    noise = rng.normal(0.0, 5.0, size=n)
    y = 8.0 * x + 20.0 + noise
    return x.astype(np.float64), y.astype(np.float64)


def _pick_first_existing_column(df: pd.DataFrame, candidates: Tuple[str, ...]) -> Optional[str]:
    for c in candidates:
        if c in df.columns:
            return c
    return None


def load_xy_from_csv(path: Path) -> Tuple[np.ndarray, np.ndarray]:
    df = pd.read_csv(path)

    x_col = _pick_first_existing_column(df, ("study_hours", "study_time", "hours", "x"))
    y_col = _pick_first_existing_column(df, ("score", "grade", "y"))

    if x_col is None or y_col is None:
        raise ValueError(
            "csv must contain columns for X and Y. "
            "X candidates: study_hours/study_time/hours/x; "
            "Y candidates: score/grade/y"
        )

    x = df[x_col].to_numpy(dtype=np.float64).reshape(-1)
    y = df[y_col].to_numpy(dtype=np.float64).reshape(-1)
    return x, y
