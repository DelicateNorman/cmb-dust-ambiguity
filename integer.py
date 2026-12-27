"""Independent global proof by clearing denominators and integer subdivision."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import json
from pathlib import Path

N = 130
S = 10**74


def expand(weights, bound, sign, cmb):
    # u=x/6 or u=5b. Each term is c u^j exp(r u).
    slopes = [v for v, w in weights] + ([F(6), F(6)] if cmb else [])

    def emit(c, j, indices, base=F(0)):
        for mask in product([0, 1], repeat=len(indices)):
            a = sum((slopes[i] for i, t in zip(indices, mask) if t), base)
            yield c * (-1) ** mask.count(0), j, a

    all_idx = list(range(len(slopes)))
    yield from emit(bound, 0, all_idx)
    for i, (v, w) in enumerate(weights):
        yield from emit(sign * w * v, 1, [k for k in all_idx if k != i])
    if cmb:
        yield from emit(sign * cmb, 0, all_idx[:-2], F(6))


def lower(terms):
    assert sum(abs(c) for c, j, r in terms) <= 10000
    assert 20000 * 18**N * 10**50 < factorial(N)
    p = [0] * (N + 1)
    for c, j, r in terms:
        assert j in (0, 1) and 0 <= r <= 18
        num, den = c.numerator * S, c.denominator
        for k in range(N + 1 - j):
            p[j + k] += num // den
            num *= r.numerator
            den *= r.denominator * (k + 1)
    p[0] -= S // 10**50
    return [
        sum(p[j] * comb(i, j) // comb(N, j) for j in range(i + 1)) for i in range(N + 1)
    ]


def split(p, u=1, v=2):
    left, right = [], []
    while p:
        left.append(p[0])
        right.append(p[-1])
        p = [((v - u) * a + u * b) // v for a, b in zip(p, p[1:])]
    return left, right[::-1]


def certify(p, depth=0):
    if min(p) > 0:
        return 1
    if depth > 75 or p[0] <= 0 or p[-1] <= 0:
        raise ValueError("strict positivity not certified")
    return sum(certify(h, depth + 1) for h in split(p))


def main(d):
    if not __debug__:
        raise RuntimeError("enable assertions")
    A, L = F(d["A"]), F(d["leak"])
    eps = F(1, 10**6)
    b = [(6 * F(t), F(w)) for t, w in d["dust"]]
    x = [(F(t) / 5, F(w)) for t, w in d["filt"]]
    assert sum(abs(p) for y, p in b) <= 1
    assert all(F(6, 8) <= r <= F(6, 5) for r, w in b)
    assert all(F(1, 5) <= r <= F(6, 5) for r, w in x)
    for kind, weights, bound, cmb, a, h in [
        ("dust", b, eps, A, 1, 6),
        ("filter", x, L, None, 5, 8),
    ]:
        for sign in [-1, 1]:
            p = lower(list(expand(weights, bound, sign, cmb)))
            print(kind, sign, certify(split(p, a, h)[1]), "positive leaves", flush=True)
    # Bound the CMB gain, using that E/(E-1)^2 decreases on E>1.
    gain = F(0)
    for v, w in x:
        t = 5 * v
        lo = sum((t**k / factorial(k) for k in range(N)), F(0))
        hi = lo + 2 * t**N / factorial(N)
        E = hi if w > 0 else lo
        gain += w * E / (E - 1) ** 2
    assert gain > 0
    assert A > F("9.518901345823747476e-6")
    assert (L + eps * sum(abs(w) for v, w in x)) / gain < F("9.518901345823747478e-6")
    print("both endpoints certified with integers and rationals")


if __name__ == "__main__":
    main(json.loads(Path("certificate.json").read_text()))
