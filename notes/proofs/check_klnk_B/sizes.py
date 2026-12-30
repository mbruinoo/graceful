#!/usr/bin/env python3
"""The numerical conditions of klnk_B for many (k, g), and the sizes compared with the earlier ones."""
from math import log, ceil, sqrt, exp
def W(k, g): return ceil(max(4e5*log(32*k**4), 400*g*log(16*g*k**4)))
def check(k, g):
    L = log(32*k**4); w = W(k, g); D = ceil(sqrt(3*(w+1)*L)); M = 4*(D+2)
    p, e = 1, 0
    while p < M*k: p *= 5; e += 1
    lam = 2*e + 4
    ok = [lam <= D,                                     # lambda <= Delta
          D + 2 <= w/360,
          100*(8*(D+2)*k + lam*k) <= 2.5*w*k,           # supply, Q >= 5Wk/2
          2.5*w > 5*(D+2),                              # s > 0
          3*(w+1)*L >= 2*L*((w+1) + D/3),               # Bernstein: exp(-D^2/(2(W+1+D/3))) <= e^-L
          (2.5*w*k)/(80000*k) >= 12*L,                  # spread
          4*k*exp(-L) + 4*k*exp(-12*L) < 1/k**2]
    return all(ok)
n = 0
for k in list(range(2, 3000)) + [10**j for j in range(4, 13)] + [2**j for j in range(12, 41)]:
    for g in sorted({1, 2, 3, max(1, k.bit_length()//2), max(1, k.bit_length()-1)}):
        if g <= log(k, 2) + 1e-9:
            assert check(k, g), (k, g); n += 1
print(f"conditions hold on {n} pairs (k, g)")
# control: with 4*10^4 in place of 4*10^5 the supply condition must break
_W = W
def W(k, g): return ceil(max(4e4*log(32*k**4), 400*g*log(16*g*k**4)))
assert not check(8, 1); print("control: constant 4e4 breaks a condition")
W = _W
def alltrees(k, g=1):   # edges, alltrees_B
    C = 144*k*log(8*k*k)
    K = max(5e4*k*log(32*k*k), 576*g*k*log(16*g*k*k), 2*k*C)
    return (2*k+2)*K
new = lambda k: 6*W(k, 1)*k
smaller = lambda k: (W(k, 1)*k + 4)*k
print("   k        6Wk      (Wk+4)k    (2k+2)K")
for k in (5, 6, 8, 16, 32, 47, 48, 100, 1000, 10000):
    print(f"{k:6d} {new(k):10.3g} {smaller(k):10.3g} {alltrees(k):10.3g}")
first = next(k for k in range(2, 10**5) if new(k) < min(smaller(k), alltrees(k)))
assert all(new(k) < min(smaller(k), alltrees(k)) for k in range(first, 20000))
print("6Wk is the smallest of the three from k =", first, "(cyclic, k checked below 20000)")
