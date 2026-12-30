#!/usr/bin/env python3
"""Reader B: every numerical condition of smaller_B_30dec.md."""
from math import log, sqrt, exp, ceil

def conditions(k, g, C=4e5, C2=400.0, thr=None):
    lk = log(k)
    L = log(32) + 4 * lk
    W = max(C * L, C2 * g * (log(16 * g) + 4 * lk))
    D = sqrt(2.3 * W * L); E = sqrt(3 * W * L)
    lg = lambda x: log(x)
    out = {
     # case A
     "A variance":      2 * (W + 1 + D / 3) <= 2.3 * W,
     "A flat fail":     lg(4 * k) - L < -2 * lk,                     # < 1/(2k^2)
     "A supply fail":   lg(k) - W / 320 < -2 * lk - lg(2),
     "A s>0":           W / 40 > D / 1 * 1 + 2 and D <= 0.0025 * W,
     "A swap":          4 * D + 10 <= W / 80,
     # case B
     "B q>=4gk":        W / 11 >= 16 * g,
     "B variance":      (W * (1 + 1 / 11) + 4 + 1) <= 4 * W / 3,
     "B flat denom":    2 * (4 * W / 3 + 2 * E / 3) <= 3 * W,
     "B flat fail":     lg(4 * k) - L <= -3 * lk - lg(8) + 1e-9,   # equality: 4k e^-L = 1/(8k^3)
     "B s>0":           W / 11 > E + 1 + 6 * g,
     "B supply j":      W / (88 * g) >= 13 and lg(g * k) - W / (352 * g) <= -3 * lk - lg(16),
     "B supply 0":      lg(k) - W * 0.12 ** 2 / 44 <= -3 * lk - lg(16),
     "B swap 0":        3.5 * E + 5.5 + 12 * g <= W / 25,
     "B pairs":         5 * g * k < 6 * g * k and 7 * g + 1 <= 12 * g,
    }
    return out

bad = []
n = 0
ks = list(range(2, 3000)) + [2 ** j for j in range(12, 1001, 7)]
for k in ks:
    gm = k.bit_length() - 1
    for g in sorted({1, 2, 3, gm // 2, gm - 1, gm} - {0}):
        if g > gm: continue
        n += 1
        bad += [(k if k < 10**6 else k.bit_length(), g, name) for name, ok in conditions(k, g).items() if not ok]
print(f"constants: {n} pairs (k, g), {len(bad)} conditions false", bad[:5])
# controls: smaller constants must break something
c1 = [name for k in (2, 8) for name, ok in conditions(k, 1, C=1e5).items() if not ok]
c2 = [name for name, ok in conditions(2 ** 2000, 2000, C2=100).items() if not ok]
print("control, 1e5 for 4e5:", sorted(set(c1)))
print("control, 100 for 400:", sorted(set(c2)))

def size_new(k, g=1):
    L = log(32 * k ** 4)
    W = max(4e5 * L, 400 * g * log(16 * g * k ** 4))
    return (ceil(W) * k + 4) * k
def size_old(k, g=1):
    C = 144 * k * log(8 * k * k)
    K = max(5e4 * k * log(32 * k * k), 576 * g * k * log(16 * g * k * k), 2 * k * C)
    return (2 * k + 2) * K
for k in (2, 3, 4, 8, 100, 1000, 10000):
    print(f"k={k}: ceil(W0) = {ceil(4e5*log(32*k**4))}, size {size_new(k):.3g} nodes, older bound {size_old(k):.3g} edges")
lo = next(k for k in range(2, 100000) if size_new(k) < size_old(k))
print("new size is the smaller one from k =", lo, "(one cyclic factor)")
import sys
sys.exit(0 if not bad and c1 and c2 else 1)
