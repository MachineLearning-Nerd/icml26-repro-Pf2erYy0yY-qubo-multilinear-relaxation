#!/usr/bin/env python3
"""Tests for QUBO multi-linear relaxation (Pf2erYy0yY, C1)."""
import os, sys
import numpy as np
import pytest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import qubo as qu


@pytest.mark.parametrize("seed", range(5))
def test_multilinear_relaxation_no_gap(seed):
    rng = np.random.default_rng(seed); Q = qu.random_qubo(7, rng)
    bf, _ = qu.brute_force_min(Q); rm, _ = qu.relaxation_min(Q, seed=seed)
    assert abs(rm - bf) < 1e-10


@pytest.mark.parametrize("seed", range(5))
def test_vertex_property(seed):
    rng = np.random.default_rng(seed); Q = qu.random_qubo(6, rng)
    ok, _ = qu.vertex_property(Q, seed=seed); assert ok


def test_naive_relaxation_sometimes_has_gap():
    """The naive (non-multi-linear) relaxation can have a gap (unlike the always-exact multi-linear)."""
    gaps = 0
    for seed in range(8):
        rng = np.random.default_rng(seed + 50); Q = qu.random_qubo(7, rng)
        bf, _ = qu.brute_force_min(Q); nm = qu.naive_relaxation_min(Q)
        if nm < bf - 1e-6:
            gaps += 1
    assert gaps >= 2   # at least 2/8 instances show a gap (naive is NOT always exact)


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
