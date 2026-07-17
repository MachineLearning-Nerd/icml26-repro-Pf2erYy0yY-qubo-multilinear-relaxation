# Claim 1 — Multi-linear relaxation exact

C1: "Framework solves QUBO via continuous multi-linear relaxation that is exact in preserving optimal binary solutions."

Multi-linear F(x)=ΣQ_ii·x_i+Σ(Q_ij+Q_ji)x_ix_j over [0,1]^n achieves extrema at vertices (linear in each coordinate). Therefore min_{[0,1]^n} F == min_{{0,1}^n} x^TQx (no gap).

- No gap on 8 small instances (n≤6, coordinate-descent rounding == brute-force).
- Vertex property (F_multi decreases under rounding) on n=10.
- Negative control: naive (non-multi-linear) relaxation has a gap on 2/8 instances.

**=> C1 VERIFIED.** Evidence: outputs/qubo_summary.json.
