from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple

import numpy as np

from .data import load_xy_from_csv, make_toy_data
from .gradients import mse_gradients
from .loss import mse
from .params import LinearParams, save_params


@dataclass(frozen=True)
class TrainResult:
    params: LinearParams
    losses: List[float]


def train_linear_regression(
    x: np.ndarray,
    y: np.ndarray,
    *,
    lr: float = 0.01,
    epochs: int = 1000,
    init_params: Optional[LinearParams] = None,
) -> TrainResult:
    x = np.asarray(x, dtype=np.float64).reshape(-1)
    y = np.asarray(y, dtype=np.float64).reshape(-1)
    if x.shape != y.shape:
        raise ValueError(f"shape mismatch: x={x.shape}, y={y.shape}")

    params = init_params or LinearParams(w=0.0, b=0.0)
    losses: List[float] = []

    for _ in range(int(epochs)):
        y_pred = params.w * x + params.b
        losses.append(mse(y_pred, y))

        grads = mse_gradients(x, y, params)
        params = LinearParams(
            w=params.w - lr * grads.dw,
            b=params.b - lr * grads.db,
        )

    return TrainResult(params=params, losses=losses)


def _parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--data", type=str, default="", help="CSV path. If empty, uses toy data.")
    p.add_argument("--epochs", type=int, default=2000)
    p.add_argument("--lr", type=float, default=0.01)
    p.add_argument(
        "--save",
        type=str,
        default=str(Path.cwd() / "artifacts" / "case01_studytime_score_params.json"),
    )
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--toy-n", type=int, default=50)
    p.add_argument("--log-every", type=int, default=200)
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> Tuple[LinearParams, float]:
    args = _parse_args(argv)

    if args.data:
        x, y = load_xy_from_csv(Path(args.data))
    else:
        x, y = make_toy_data(n=int(args.toy_n), seed=int(args.seed))

    result = train_linear_regression(x, y, lr=float(args.lr), epochs=int(args.epochs))
    save_path = Path(args.save)
    save_params(save_path, result.params)

    final_loss = result.losses[-1] if result.losses else float("nan")

    if int(args.log_every) > 0:
        for i in range(0, len(result.losses), int(args.log_every)):
            print(f"epoch={i+1} loss={result.losses[i]:.6f}")
        print(f"epoch={len(result.losses)} loss={final_loss:.6f}")

    print(f"w={result.params.w:.6f} b={result.params.b:.6f}")
    print(f"saved={save_path}")
    return result.params, final_loss


if __name__ == "__main__":
    main()
