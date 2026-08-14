# Optimal Transport–Guided Stochastic Control: reproduction audit

This repository is a clean-room audit of **[Optimal Transport–Guided Stochastic
Control for Graph Combinatorial Optimization](https://openreview.net/forum?id=Pf2erYy0yY)**
by Yang Huang, Yifan Zhang, and Jian Cheng.

The paper formulates graph combinatorial optimization problems such as maximum
independent set, maximum clique, and MaxCut as QUBOs. It uses an exact
continuous multi-linear rewriting, then treats the objective as an energy and
uses optimal-transport-guided stochastic control with a graph neural controller
to search difficult landscapes.

Repository: <https://github.com/MachineLearning-Nerd/icml26-optimal-transport-guided-stochastic-control>

This checkout is a scoped reproduction of the exact multi-linear relaxation
mechanism. It does **not** claim that the OT bridge, learned GNN controller, or
paper benchmark results were reproduced locally.

## Claim status

| Paper claim | Status in this repository | How the status is produced |
| --- | --- | --- |
| C1 — the multi-linear QUBO relaxation preserves an optimal binary solution | `VERIFIED_SCOPED` | `repro/src/run_qubo.py` checks eight small signed QUBOs, a larger `n=10` vertex-property sample, and a naive-relaxation negative control. `repro/src/qubo.py` also exposes exhaustive binary minima and coordinate-endpoint rounding. |
| C2 — OT-guided stochastic control improves sampling toward the Boltzmann target | `NOT_REPRODUCED_LOCALLY` | No stochastic bridge, particle simulation, or transport-law verifier is in this GitHub checkout. The later companion logbook reports separate exact-bridge evidence; it is not local evidence. |
| C3 — a learned graph controller improves held-out graph optimization | `NOT_REPRODUCED_LOCALLY` | No GNN, author dataset, checkpoint, held-out graph campaign, or benchmark table is present here. The companion logbook is linked for provenance only. |

The C1 label is scoped: the theorem is the coordinate-affinity/vertex
argument, while the checked-in numerical campaign confirms the contract on
finite instances. It is not a claim that C2 or C3 were run by this repository.

## How each claim is produced

### C1 — exact multi-linear relaxation

`repro/src/run_qubo.py` uses seeds `0..7` and dimensions `n=4..6` to:

1. compute the exact binary minimum by enumerating all `2^n` vertices;
2. round random interior points coordinate-by-coordinate to an endpoint that
   does not increase the multi-linear objective;
3. compare the resulting relaxation minimum with the binary minimum; and
4. run the same vertex-property check at `n=10` plus a naive continuous-QUBO
   negative control.

The checked-in result is `outputs/qubo_summary.json`: no gap, vertex property,
and a naive gap all pass. `repro/tests/test_qubo.py` contains 11 tests covering
the no-gap, vertex, and negative-control contracts.

### C2 and C3 — external companion boundary

The [Hugging Face companion logbook](https://huggingface.co/spaces/DineshAI/Pf2erYy0yY)
contains a later, separate artifact. Its pages describe an exact stochastic
bridge audit and a 56-case held-out graph benchmark. Those claims are not
checked-in outputs of this Git repository; no local README status upgrades them.

## Reproduce

Install the declared dependencies, then run:

```bash
python3 -m pip install -e '.[test]'
python3 repro/src/run_qubo.py
python3 repro/src/verify_results.py
python3 -m pytest -q
python3 repro/src/publication_gate.py --skip-producers
```

The campaign is CPU-only. It uses synthetic QUBOs and no private checkpoint,
author dataset, remote evaluator, or paid compute.

## Repository contents

| Path | Purpose |
| --- | --- |
| `repro/src/qubo.py` | Multi-linear objective, binary enumeration, endpoint rounding, and naive negative control. |
| `repro/src/run_qubo.py` | Deterministic C1 producer and JSON summary writer. |
| `repro/src/verify_results.py` | Independent NumPy verifier, including an explicit naive-relaxation counterexample. |
| `repro/tests/test_qubo.py` | 11 implementation-level tests for C1 and its controls. |
| `outputs/` | Small regenerated JSON evidence records. |
| `sources.json` | Corrected paper metadata and source provenance. |
| `docs/` | Claim, branch, source, research-log, and publication-gate records. |

## Branch map

The original repository contained one branch, `master`. It is normalized to
the canonical `main` branch; there were no `orx/*` or parallel experiment
branches. See [`docs/BRANCH_AUDIT.md`](docs/BRANCH_AUDIT.md).

## Source and evidence boundaries

- The authoritative paper identifier is OpenReview `Pf2erYy0yY`.
- The legacy logbook claimed arXiv `2605.10917`, but that identifier is for a
  different paper, *Optimal and Scalable MAPF via Multi-Marginal Optimal
  Transport and Schrödinger Bridges*. It is not used as this paper's citation.
- The OpenReview forum and final PDF URLs are retained in
  [`sources.json`](sources.json). The PDF is not copied from an unverified
  mirror because noninteractive OpenReview retrieval returned browser
  verification during this audit.
- The external Hugging Face logbook is pinned as a separate artifact at commit
  [`391665b3aa5f`](https://huggingface.co/spaces/DineshAI/Pf2erYy0yY/commit/391665b3aa5f07fe48b444a8b26b39968a693466).
- No author implementation repository or checkpoint is claimed here.

## Citation

```bibtex
@inproceedings{huang2026optimal,
  title     = {Optimal Transport-Guided Stochastic Control for Graph Combinatorial Optimization},
  author    = {Yang Huang and Yifan Zhang and Jian Cheng},
  booktitle = {Proceedings of the 43rd International Conference on Machine Learning},
  year      = {2026},
  url       = {https://openreview.net/forum?id=Pf2erYy0yY}
}
```

## Thank you

Thank you to Yang Huang, Yifan Zhang, and Jian Cheng for sharing this work and
for connecting exact multilinear optimization with optimal-transport-guided
sampling. This audit is intended as a respectful companion: it reports the
verified C1 mechanism and keeps the unrun OT and benchmark claims visible
instead of presenting a small synthetic check as a full reproduction.

## License and attribution

The audit scripts and documentation are maintained by
`MachineLearning-Nerd`. The paper and the external companion artifact remain
the authors' work and are cited above.
