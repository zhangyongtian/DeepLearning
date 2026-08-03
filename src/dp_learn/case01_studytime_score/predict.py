from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable, List, Optional

import numpy as np

from .model import forward
from .params import LinearParams, load_params


def predict(x: Iterable[float], params: LinearParams) -> np.ndarray:
    arr = np.asarray(list(x), dtype=np.float64).reshape(-1)
    return forward(arr, params)


def _parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument(
        "--params",
        type=str,
        default=str(Path.cwd() / "artifacts" / "case01_studytime_score_params.json"),
    )
    p.add_argument("x", nargs="*", type=float)
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> np.ndarray:
    args = _parse_args(argv)
    params = load_params(Path(args.params))
    xs = args.x if args.x else [1.0, 5.0, 10.0]
    y = predict(xs, params)
    for x, yy in zip(xs, y.tolist()):
        print(f"x={x:.6f} y_pred={yy:.6f}")
    return y


if __name__ == "__main__":
    main()
