"""Numerical search on two grids. The continuous verification is separate."""

import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog


def solve(eps, n, m):
    x = np.linspace(1, 6, n + 1)
    b = np.linspace(1 / 8, 1 / 5, m + 1)
    g = np.exp(x) / np.expm1(x) ** 2
    v = np.outer(x, b)
    d = v / np.expm1(v)
    a = np.column_stack((eps * g, d, -d))
    scale = 1000.0
    G = np.vstack((scale * a, -scale * a, np.r_[0.0, np.ones(2 * (m + 1))]))
    h = np.r_[np.full(2 * (n + 1), eps * scale), 1.0]
    res = linprog(
        np.r_[-1.0, np.zeros(2 * (m + 1))],
        G,
        h,
        method="highs-ds",
        options={
            "primal_feasibility_tolerance": 1e-9,
            "dual_feasibility_tolerance": 1e-9,
        },
    )
    if not res.success:
        raise ValueError(res.message)
    theta = res.x[1 : m + 2] - res.x[m + 2 :]
    u = -res.ineqlin.marginals
    w = (u[: n + 1] - u[n + 1 : -1]) * scale * eps
    print("factor", res.x[0], g @ w, abs(w).sum(), abs(w @ d).max() / eps)
    print(
        "dust",
        [(round(float(t), 6), round(float(val), 8)) for t, val in zip(b, theta) if val],
    )
    print(
        "filter",
        [(round(float(t), 6), round(float(val), 8)) for t, val in zip(x, w) if val],
    )

    def rows(X, W):
        return [[format(t, ".14g"), format(val, ".17g")] for t, val in zip(X, W) if val]

    return dict(A=str(float(res.x[0] * eps)), dust=rows(b, theta), filter=rows(x, w))


if __name__ == "__main__":
    Path("trial.json").write_text(json.dumps(solve(1e-6, 300, 120), indent=2) + "\n")
