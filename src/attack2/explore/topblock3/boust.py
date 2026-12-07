"""Boustrophedon solutions of CP(h,t).
Lemma B: on a progression x_0<...<x_{L-1} (difference r, L>=3) the zigzag cycle
  x_{2j} -> x_{2j+2},  x_{2j+1} -> x_{2j-1},  x_1 -> x_0,  top turn x_{L-1}<->x_{L-2} side
has sums = {2x_1,...,2x_{L-2}} + {2x_0 + r, 2x_{L-1} - r}.
Family BQ: q = h+1-t, r = largest odd number <= q, Q = floor(q/2); if n - Q = 0 mod r and
n - Q >= 2r (or Q = 0), then sigma = identity except the boustrophedon on each class
a, a+r, ..., n-Q+a  (a = 1..Q)."""
from frame import cp_target, is_cp

def zigzag(xs):
    L = len(xs); s = {}
    assert L >= 3
    for i in range(L):
        if i % 2 == 0:
            s[xs[i]] = xs[i+2] if i + 2 < L else xs[i-1] if i == L-1 else xs[i+1]
        else:
            s[xs[i]] = xs[i-2] if i >= 2 else xs[0]
    return s

def bq(h, t):
    n = 2*h + 1 - t; q = h + 1 - t; Q = q // 2
    r = q if q % 2 else q - 1
    sig = {i: i for i in range(1, n+1)}
    if Q == 0: return sig
    if (n - Q) % r or n - Q < 2*r: return None
    for a in range(1, Q+1):
        sig.update(zigzag(list(range(a, n - Q + a + 1, r))))
    return sig

if __name__ == "__main__":
    cnt = 0; bad = 0
    for h in range(1, 201):
        for t in range(1, h+2):
            s = bq(h, t)
            if s is None: continue
            cnt += 1
            if not is_cp(h, t, s): bad += 1; print("FAIL", h, t)
    print("BQ instances", cnt, "failures", bad)
    print("covered t for h=30:", [t for t in range(1, 32) if bq(30, t) is not None])
