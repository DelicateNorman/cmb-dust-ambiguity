"""Arb enclosures over both continuous intervals. No reliance on fitted extrema."""

from fractions import Fraction as F
import json
from pathlib import Path
from flint import arb, arb_series, ctx

ctx.prec = 224
N = ctx.cap = 32


def ball(a):
    return arb(a.numerator) / a.denominator


def g(x):
    u = x.exp()
    return u / (u - 1) ** 2


def mix(x, pairs):
    total = 0
    for b, c in pairs:
        z = x * ball(b)
        total += (z / (z.exp() - 1)) * ball(c)
    return total


def certify(fun, low, high, R, M, tol):
    work = [(low, high, 0)]
    leaves = depth = 0
    while work:
        left, h, d = work.pop()
        mid = (left + h) / 2
        rad = (h - left) / 2
        if rad <= R / 8:
            a = fun(arb_series([ball(mid), 1]))
            assert a.prec == N
            ratio = ball(rad / R)
            tail = M * ratio**N / (1 - ratio)
            b = abs(a[N - 1])
            for j in reversed(range(N - 1)):
                b = abs(a[j]) + ball(rad) * b
            if b + tail < ball(tol):
                leaves += 1
                depth = max(d, depth)
                continue
            if abs(a[0]) > ball(tol):
                raise ValueError("violated inside interval")
        if d > 96:
            raise ValueError("not certified")
        work.extend([(left, mid, d + 1), (mid, h, d + 1)])
    return leaves, depth


def read_num(s):
    assert isinstance(s, str)
    return F(s)


def verify(data):
    if not __debug__:
        raise RuntimeError("enable assertions")
    A = read_num(data["A"])
    L = read_num(data["leak"])
    dust, filt = [
        [(read_num(x), read_num(w)) for x, w in data[key]] for key in ("dust", "filt")
    ]
    eps = F(1, 10**6)
    assert F("9.518901345823747476e-6") < A < 1 and L > 0
    assert all(F(1, 8) <= b <= F(1, 5) for b, p in dust)
    assert sum(abs(p) for b, p in dust) <= 1
    assert all(1 <= x <= 6 for x, q in filt)
    norm = sum(abs(q) for x, q in filt)
    assert norm <= 8
    gain = sum(ball(q) * g(ball(x)) for x, q in filt)
    assert gain > 0
    upper = ball(L + eps * norm) / gain
    assert upper < ball(F("9.518901345823747478e-6"))
    xcheck = certify(
        lambda x: g(x) * ball(A) + mix(x, dust), F(1), F(6), F(1, 2), 32, eps
    )
    bcheck = certify(lambda b: mix(b, filt), F(1, 8), F(1, 5), F(1, 16), 64, L)
    return xcheck, bcheck, ball(A), upper


if __name__ == "__main__":
    print(verify(json.loads(Path("certificate.json").read_text())))
