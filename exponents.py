"""Outward evaluation of the analytic constants, using 192-bit Arb."""
from flint import arb as R, ctx

ctx.prec = 192
pi = R.pi()
L = 100 * pi**2


def s(y):
    return y / ((L + y).sqrt() + L.sqrt())**2


def level(a, b, h):
    return ((a + b + 2 * h) / (b - a)).acosh()


a, b = s(1), s(36)
A = 1 - level(a,b,0)/((2-a-b)/(b-a)).acosh()
u, v = R(1)/64, R(1)/25
V = level(u,v,v)
W = level(u,v,pi**2/9)
U = level(R(1),36,4*pi**2/v)
B = 1 - (R(7)/5).log()*(W-V)/(U*W)
if not __debug__:
    raise RuntimeError("enable assertions")
assert 0 < V < W and R("0.94458") < A < R("0.94459")
assert R("0.96171") < B < R("0.96172")
print("exponent bounds", A, B)
print("V W U", V, W, U)
