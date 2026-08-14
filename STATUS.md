# Optimal Transport–Guided Stochastic Control reproduction status

This file describes the evidence checked into the canonical `main` branch.

- Repository: `MachineLearning-Nerd/icml26-optimal-transport-guided-stochastic-control`
- Former repository: `MachineLearning-Nerd/icml26-repro-Pf2erYy0yY-qubo-multilinear-relaxation`
- Paper: *Optimal Transport–Guided Stochastic Control for Graph Combinatorial Optimization*
- Paper identifier: OpenReview `Pf2erYy0yY`
- Overall status: `SCOPED_PASS` for the C1 mechanism audit; not a full paper reproduction.
- Claim status: C1 `VERIFIED_SCOPED`; C2 and C3 `NOT_REPRODUCED_LOCALLY`.
- C1 evidence: eight small signed QUBOs, a sampled `n=10` vertex-property check, and a naive-relaxation negative control; the producer records all three checks as true.
- Compute boundary: local CPU and synthetic QUBOs; no author dataset, checkpoint, remote evaluator, or paid compute.
- Source correction: legacy arXiv `2605.10917` was removed from the paper association because it identifies a different MAPF paper; OpenReview remains authoritative.
- External companion: the later Hugging Face artifact is linked in the README but is not canonical local evidence.

The claim boundaries and provenance correction are documented in
[`docs/CLAIM_EVIDENCE.md`](docs/CLAIM_EVIDENCE.md) and
[`docs/SOURCE_AUDIT.md`](docs/SOURCE_AUDIT.md).
