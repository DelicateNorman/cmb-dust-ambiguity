"""Find contact candidates. These equations do not certify optimality."""

import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 72
D = mp.mpf
eps = D("1e-6")


def g(x):
    return mp.exp(x) / mp.expm1(x) ** 2


def h(x):
    return x / mp.expm1(x)


def equations(*v):
    A, L = v[:2]
    X = [D(1), *v[2:4], D(6)]
    B = [D(1) / 8, *v[4:6], D(1) / 5]
    p, q = v[6:10], v[10:]

    def f(x):
        return A * g(x) + sum(a * h(x * b) for a, b in zip(p, B))

    def w(b):
        return sum(r * h(x * b) for r, x in zip(q, X))

    def hp(z):
        return 1 / mp.expm1(z) - z * g(z)

    return [
        *(f(x) - (-1) ** i * eps for i, x in enumerate(X)),
        *(
            -A * g(x) * mp.coth(x / 2) + sum(a * b * hp(x * b) for a, b in zip(p, B))
            for x in X[1:3]
        ),
        sum(abs(a) for a in p) - 1,
        *(w(b) + (-1) ** j * L for j, b in enumerate(B)),
        *(sum(r * x * hp(x * b) for r, x in zip(q, X)) for b in B[1:3]),
        sum(r * g(x) for r, x in zip(q, X)) - 1,
    ]


case = json.loads(Path("trial.json").read_text())
p, q = case["dust"], case["filter"]
start = (
    [D(case["A"]), D("2.09e-6")]
    + [D(x) for x, w in q[1:3] + p[1:3]]
    + [D(w) for x, w in p + q]
)
ans = mp.matrix(start)
for _ in range(9):
    ans -= mp.lu_solve(mp.mp.jacobian(equations, ans), mp.matrix(equations(*ans)))
ans = list(ans)
print(
    "A, noise plus leakage",
    mp.nstr(ans[0], 38),
    mp.nstr(ans[1] + eps * sum(map(abs, ans[10:])), 38),
)
print("residual", mp.nstr(max(map(abs, equations(*ans))), 8))
print("contacts", list(map(lambda v: mp.nstr(v, 14), ans[2:6])))


def rows(X, W):
    return [[mp.nstr(x, 44), mp.nstr(w, 44)] for x, w in zip(X, W)]


scale = 1 - D("1e-19")
data = dict(
    A=mp.nstr(ans[0] * scale, 44),
    leak=mp.nstr(ans[1] + D("1e-25"), 44),
    dust=rows([D(1) / 8, *ans[4:6], D(1) / 5], [scale * a for a in ans[6:10]]),
    filt=rows([D(1), *ans[2:4], D(6)], ans[10:]),
)
Path("certificate.json").write_text(json.dumps(data, indent=2) + "\n")
