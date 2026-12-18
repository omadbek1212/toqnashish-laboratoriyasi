"""Bir o'lchamli elastik va to'liq noelastik to'qnashish simulyatori."""
from dataclasses import asdict, dataclass
import csv
import math
from pathlib import Path


@dataclass(frozen=True)
class Result:
    model: str
    m1: float
    m2: float
    u1: float
    u2: float
    v1: float
    v2: float
    p_before: float
    p_after: float
    k_before: float
    k_after: float
    momentum_error: float
    energy_error: float
    energy_loss: float
    loss_percent: float
    momentum_ok: bool
    energy_ok: bool


def calculate(m1: float, m2: float, u1: float, u2: float) -> list[Result]:
    if not all(math.isfinite(x) for x in (m1, m2, u1, u2)):
        raise ValueError("Barcha qiymatlar chekli son bo'lishi kerak.")
    if m1 <= 0 or m2 <= 0:
        raise ValueError("Massalar noldan katta bo'lishi kerak.")
    total = m1 + m2
    p0 = m1 * u1 + m2 * u2
    k0 = 0.5 * m1 * u1 ** 2 + 0.5 * m2 * u2 ** 2
    common = p0 / total
    elastic_v1 = ((m1 - m2) / total) * u1 + (2 * m2 / total) * u2
    elastic_v2 = (2 * m1 / total) * u1 + ((m2 - m1) / total) * u2
    p_scale = max(abs(m1 * u1), abs(m2 * u2), abs(p0))
    results = []
    for model, v1, v2 in (
        ("Elastik", elastic_v1, elastic_v2),
        ("To'liq noelastik", common, common),
    ):
        p1 = m1 * v1 + m2 * v2
        k1 = 0.5 * m1 * v1 ** 2 + 0.5 * m2 * v2 ** 2
        p_error, k_error = p1 - p0, k1 - k0
        p_tol = 1e-10 * max(p_scale, abs(m1 * v1), abs(m2 * v2))
        k_tol = 1e-10 * max(k0, k1)
        loss = -k_error
        if -k_tol <= loss <= 0:
            loss = 0.0
        results.append(Result(
            model, m1, m2, u1, u2, v1, v2, p0, p1, k0, k1,
            p_error, k_error, loss, 100 * loss / k0 if k0 else 0.0,
            abs(p_error) <= p_tol,
            abs(k_error) <= k_tol if model == "Elastik" else k_error <= k_tol,
        ))
    return results


def save_csv(results: list[Result], path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    with (path / "natijalar.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(results[0])))
        writer.writeheader()
        writer.writerows(asdict(r) for r in results)


if __name__ == "__main__":
    save_csv(calculate(2, 3, 4, -1), Path("natijalar"))
    print("Natijalar natijalar/natijalar.csv fayliga saqlandi.")
