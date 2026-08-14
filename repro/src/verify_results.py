"""Independently verify the local QUBO mechanism contract."""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]


def f_multi(x: np.ndarray, q: np.ndarray) -> float:
    value = float(np.dot(np.diag(q), x))
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            value += float((q[i, j] + q[j, i]) * x[i] * x[j])
    return value


def binary_minimum(q: np.ndarray) -> float:
    return min(
        f_multi(np.asarray(bits, dtype=float), q)
        for bits in itertools.product((0.0, 1.0), repeat=q.shape[0])
    )


def round_to_vertex(x: np.ndarray, q: np.ndarray) -> np.ndarray:
    vertex = x.copy()
    while True:
        changed = False
        for i in range(len(vertex)):
            zero = vertex.copy()
            one = vertex.copy()
            zero[i] = 0.0
            one[i] = 1.0
            endpoint = 0.0 if f_multi(zero, q) <= f_multi(one, q) else 1.0
            if vertex[i] != endpoint:
                vertex[i] = endpoint
                changed = True
        if not changed:
            return vertex


def main() -> int:
    rng = np.random.default_rng(93)
    rounding_checks = 0
    max_violation = 0.0

    for _ in range(12):
        n = int(rng.integers(3, 8))
        matrix = rng.standard_normal((n, n))
        q = (matrix + matrix.T) / 2.0
        binary = binary_minimum(q)
        for _ in range(40):
            interior = rng.random(n)
            vertex = round_to_vertex(interior, q)
            violation = f_multi(vertex, q) - f_multi(interior, q)
            max_violation = max(max_violation, violation)
            rounding_checks += 1

            # Rounding cannot go below the exact binary minimum.
            if f_multi(vertex, q) < binary - 1e-10:
                max_violation = float("inf")

    # Small exact counterexample for the naive x^T Q x relaxation.
    q_control = np.asarray([[-4.0, -3.0], [-3.0, 4.0]])
    control_point = np.asarray([1.0, 0.75])
    control_binary = binary_minimum(q_control)
    control_naive = float(control_point @ q_control @ control_point)

    checks = {
        "rounding_never_increases_multilinear": max_violation <= 1e-10,
        "rounding_vertices_respect_binary_minimum": bool(np.isfinite(max_violation)),
        "explicit_naive_relaxation_gap": control_naive < control_binary - 1e-10,
    }
    report = {
        "seed": 93,
        "cases": 12,
        "rounding_checks": rounding_checks,
        "max_rounding_violation": float(max_violation),
        "control_binary_minimum": control_binary,
        "control_naive_value": control_naive,
        "checks": checks,
        "all_checks_pass": all(checks.values()),
    }
    destination = ROOT / "outputs" / "verification.json"
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
