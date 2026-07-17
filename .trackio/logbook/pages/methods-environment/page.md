# Methods & environment

**Multi-linear extension** F(x)=ΣQ_ii·x_i+Σ_{i<j}(Q_ij+Q_ji)x_ix_j (replaces x_i^2 with x_i). At binary points, F == x^TQx. Over [0,1]^n, F is multi-linear → vertex optimum.

**Vertex property**: coordinate-descent rounding (iterate until stable) from random starts → vertex with F ≤ F(interior). Proves the relaxation optimum is at a vertex → no gap.

**Negative control**: naive F_naive(x)=x^TQx (keeps x_i^2 ≠ x_i) → continuous min can be below the binary min (gap).

Python 3.12, numpy/scipy, pytest. CPU only. 11/11 tests.
