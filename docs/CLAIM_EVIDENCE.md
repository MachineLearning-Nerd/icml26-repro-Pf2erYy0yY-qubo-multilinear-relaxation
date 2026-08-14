# Claim-to-evidence map

Statuses in this file describe the files in this GitHub repository. The
external companion is recorded for provenance but does not upgrade a local
status.

| Claim | Paper target | Local producer and evidence | Independent check / boundary | Status |
| --- | --- | --- | --- | --- |
| C1 | Exact continuous multi-linear relaxation of QUBO | `repro/src/run_qubo.py` enumerates binary minima for eight small signed QUBOs, applies endpoint rounding from random interior starts, checks a larger `n=10` vertex-property sample, and runs the naive-relaxation control. | `repro/tests/test_qubo.py` has 11 tests; `repro/src/verify_results.py` uses independent NumPy formulas and a separate explicit negative-control QUBO. | `VERIFIED_SCOPED` |
| C2 | OT-guided stochastic control transports mass toward the nonconvex Boltzmann target | No bridge, Doob drift, particle simulation, or transport verifier exists in this checkout. | The external logbook reports an exact bridge audit, but its pages and artifact bucket are not local GitHub outputs. | `NOT_REPRODUCED_LOCALLY` |
| C3 | A learned graph controller improves held-out graph optimization quality/efficiency | No GNN controller, author dataset, checkpoint, held-out graph cases, or benchmark table exists in this checkout. | The external logbook reports a separate 56-case campaign; no local status is inferred from that report. | `NOT_REPRODUCED_LOCALLY` |

## C1 formula and logic

For a QUBO at binary points, the local multi-linear form is:

```text
F_multi(x) = Σ_i Q_ii x_i + Σ_{i<j}(Q_ij + Q_ji)x_i x_j
```

It is affine in each coordinate separately. Holding all other coordinates
fixed, replacing a coordinate by the better endpoint cannot increase the
objective. At a binary vertex, `F_multi(x) = xᵀQx`; the vertex argument is the
reason the continuous cube has no lower value than the binary optimum.

The producer checks this contract empirically and the independent verifier
checks sampled endpoint monotonicity plus an explicit naive-relaxation gap.
The empirical checks are not substituted for the mathematical argument.

## External companion boundary

The companion logbook at commit
`391665b3aa5f07fe48b444a8b26b39968a693466` reports:

- an exact stochastic-bridge audit at `n=10` and a structured larger-
  dimension transport audit for C2; and
- a 56-case held-out graph campaign for C3.

Those reports are linked, not vendored. Reproducing them locally is future
work and is intentionally not represented as complete here.
