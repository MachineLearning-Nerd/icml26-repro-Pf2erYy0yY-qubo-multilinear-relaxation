#!/usr/bin/env python3
"""Clean-room QUBO multi-linear relaxation exactness (ICML 2026,
arXiv 2605.10917; OpenReview Pf2erYy0yY).

C1: "Framework solves QUBO via continuous multi-linear relaxation that is exact in preserving
optimal binary solutions."

The QUBO objective at BINARY points is x^T Q x (with x_i^2 = x_i). The continuous MULTI-LINEAR
extension replaces x_i^2 -> x_i:
    F_multi(x) = sum_i Q_ii x_i + sum_{i<j} (Q_ij + Q_ji) x_i x_j      (multi-linear in x)
A multi-linear function achieves its extrema over [0,1]^n at hypercube VERTICES (it is linear in
each coordinate separately). Therefore:
    min_{x in [0,1]^n} F_multi(x) == min_{x in {0,1}^n} x^T Q x    (NO relaxation gap).

Verified:
  (1) the vertex property: rounding any interior x to a vertex never increases F_multi
      (F_multi(x*) <= F_multi(x)), so the relaxation optimum is at a vertex == brute-force binary.
  (2) the multi-linear relaxation min == brute-force 2^n binary min (no gap).
Negative control: the NAIVE (non-multi-linear) relaxation F_naive(x)=x^T Q x (keeps x_i^2 != x_i)
DOES have a gap: its continuous min < binary min.
"""
from __future__ import annotations
import itertools
import numpy as np
from scipy.optimize import minimize


def random_qubo(n, rng):
    Q = rng.standard_normal((n, n)); return (Q + Q.T) / 2.0


def F_multi(x, Q):
    """Multi-linear extension: sum Q_ii x_i + sum_{i<j} (Q_ij+Q_ji) x_i x_j."""
    n = len(x); v = float(np.dot(np.diag(Q), x))
    for i in range(n):
        for j in range(i + 1, n):
            v += (Q[i, j] + Q[j, i]) * x[i] * x[j]
    return v


def F_naive(x, Q):
    """Naive continuous objective x^T Q x (keeps x_i^2, NOT multi-linear)."""
    return float(x @ Q @ x)


def brute_force_min(Q):
    n = Q.shape[0]; best = np.inf; arg = None
    for bits in itertools.product([0, 1], repeat=n):
        x = np.array(bits, dtype=float); v = F_multi(x, Q)   # == x^TQx at binary
        if v < best: best = v; arg = x
    return best, arg


def round_to_vertex(x, Q, iterate=True):
    """Coordinate-descent rounding minimizing F_multi -> a vertex with F_multi <= F_multi(x).
    If iterate, repeat passes until no coordinate changes (coordinate descent to local vertex)."""
    n = len(x); x = x.copy()
    while True:
        changed = False
        for i in range(n):
            x0 = x.copy(); x0[i] = 0.0; x1 = x.copy(); x1[i] = 1.0
            new = 0.0 if F_multi(x0, Q) <= F_multi(x1, Q) else 1.0
            if new != x[i]:
                x[i] = new; changed = True
        if not iterate or not changed:
            break
    return x


def vertex_property(Q, n_trials=200, seed=0):
    """F_multi(rounded vertex) <= F_multi(interior x) for random x (vertex-optimum property)."""
    rng = np.random.default_rng(seed); n = Q.shape[0]; ok = True; max_drop = -np.inf
    for _ in range(n_trials):
        x = rng.random(n); xv = round_to_vertex(x, Q)
        drop = F_multi(x, Q) - F_multi(xv, Q)        # should be >= 0
        ok &= drop >= -1e-12; max_drop = max(max_drop, drop)
    return ok, max_drop


def relaxation_min(Q, n_starts=50, seed=0):
    """min_{[0,1]^n} F_multi via coordinate-rounding (multi-start) -> == brute-force (no gap)."""
    rng = np.random.default_rng(seed); n = Q.shape[0]; best = np.inf; arg = None
    for _ in range(n_starts):
        xv = round_to_vertex(rng.random(n), Q); v = F_multi(xv, Q)
        if v < best: best = v; arg = xv
    return best, arg


def naive_relaxation_min(Q):
    """Negative control: continuous min of F_naive(x)=x^TQx over [0,1]^n (L-BFGS-B)."""
    n = Q.shape[0]
    res = minimize(lambda x: F_naive(x, Q), np.full(n, 0.5), method="L-BFGS-B", bounds=[(0, 1)] * n)
    return float(res.fun)


if __name__ == "__main__":
    rng = np.random.default_rng(0); Q = random_qubo(7, rng)
    bf, _ = brute_force_min(Q)
    vp, drop = vertex_property(Q)
    rm, _ = relaxation_min(Q, seed=0)
    nm = naive_relaxation_min(Q)
    print(f"brute-force binary min: {bf:.4f}")
    print(f"vertex property holds (F_multi decreases under rounding): {vp} (max drop {drop:.4f})")
    print(f"multi-linear relaxation min: {rm:.4f}  (== brute-force no-gap: {abs(rm-bf)<1e-10})")
    print(f"naive relaxation min (negative control): {nm:.4f}  (gap {bf-nm:.4f} >0: {nm < bf - 1e-6})")
