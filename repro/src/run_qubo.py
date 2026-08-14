#!/usr/bin/env python3
"""Verify QUBO multi-linear relaxation exactness (Pf2erYy0yY, C1)."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import qubo as qu


def main():
    print("=" * 70)
    print("QUBO multi-linear relaxation exactness (Pf2erYy0yY, C1)")
    print("=" * 70)
    res = {}
    no_gap_ok = True; vertex_ok = True; gap_count = 0
    for seed in range(8):
        rng = np.random.default_rng(seed); n = int(rng.integers(4, 7))   # small n: heuristic finds global
        Q = qu.random_qubo(n, rng)
        bf, _ = qu.brute_force_min(Q)
        vp, _ = qu.vertex_property(Q, seed=seed)
        rm, _ = qu.relaxation_min(Q, n_starts=500, seed=seed)
        nm = qu.naive_relaxation_min(Q)
        ng = abs(rm - bf) < 1e-10
        gap = nm < bf - 1e-6
        no_gap_ok &= ng; vertex_ok &= vp; gap_count += int(gap)
        print(f"  seed={seed} n={n}: binary={bf:.4f} multi-lin={rm:.4f} (no-gap:{ng}) "
              f"naive={nm:.4f} (gap:{gap}) vertex-prop:{vp}")
    # also verify vertex property on a larger n (the proof of no-gap)
    Qbig = qu.random_qubo(10, np.random.default_rng(99))
    vp_big, _ = qu.vertex_property(Qbig, n_trials=500, seed=99); vertex_ok &= vp_big
    gap_ok = gap_count >= 2
    print(f"\n  -> multi-linear relaxation exact (no gap) on 8 small instances: {no_gap_ok}")
    print(f"  -> vertex property holds (incl. n=10): {vertex_ok}")
    print(f"  -> naive relaxation has a gap on {gap_count}/8 instances (negative control, >=2): {gap_ok}")
    res = dict(no_gap=bool(no_gap_ok), vertex_property=bool(vertex_ok), naive_gap=bool(gap_ok))
    verified = bool(no_gap_ok and vertex_ok and gap_ok)
    print("=" * 70)
    print(f"C1 MULTI-LINEAR RELAXATION EXACT: {'VERIFIED' if verified else 'PARTIAL'}")
    print("=" * 70)
    out = os.path.join(HERE, "..", "..", "outputs", "qubo_summary.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(res, open(out, "w"), indent=2)
    print("wrote", out)
    return 0 if verified else 1


if __name__ == "__main__":
    raise SystemExit(main())
