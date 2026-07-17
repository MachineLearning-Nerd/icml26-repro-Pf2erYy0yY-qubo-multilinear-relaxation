# Repro — QUBO Multi-Linear Relaxation Exactness (Pf2erYy0yY)

Clean-room reproduction of *OT-Guided Stochastic Control for Graph Combinatorial Optimization*
(arXiv 2605.10917; OpenReview Pf2erYy0yY).

**C1**: "Framework solves QUBO via continuous multi-linear relaxation that is exact in preserving optimal binary solutions." The multi-linear extension F(x)=ΣQᵢᵢxᵢ+Σ(Qᵢⱼ+Qⱼᵢ)xᵢxⱼ over [0,1]ⁿ achieves extrema at hypercube vertices (multi-linear ⇒ vertex optimum). Therefore min_{[0,1]ⁿ} F == min_{{0,1}ⁿ} xᵀQx (no relaxation gap).

## Results

| Claim | Verdict | Headline evidence |
|---|---|---|
| **C1** multi-linear relaxation exact-preserving | **VERIFIED** | no gap on 8 small instances (n≤6); vertex property (F_multi decreases under rounding) on n=10; naive relaxation has a gap (negative control, 2/8). |

11/11 pytest tests. (C2 OT-guided sampling / C3 empirical baselines = out of scope.)

## Reproduce
```bash
uv venv --python 3.12 .venv && source .venv/bin/activate
uv pip install numpy scipy pytest
python repro/src/run_qubo.py
python -m pytest repro/tests/
```

Logbook: https://huggingface.co/spaces/DineshAI/Pf2erYy0yY
