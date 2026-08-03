from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Any, Dict


@dataclass(frozen=True)
class LinearParams:
    w: float
    b: float

    def to_dict(self) -> Dict[str, float]:
        d = asdict(self)
        return {"w": float(d["w"]), "b": float(d["b"])}

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> "LinearParams":
        if "w" not in d or "b" not in d:
            raise ValueError("params dict must contain keys: w, b")
        return LinearParams(w=float(d["w"]), b=float(d["b"]))


def save_params(path: Path, params: LinearParams) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(params.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")


def load_params(path: Path) -> LinearParams:
    d = json.loads(path.read_text(encoding="utf-8"))
    return LinearParams.from_dict(d)
