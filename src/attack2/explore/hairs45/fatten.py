#!/usr/bin/env python3
"""Fattened offset-0 deals: k = (2m+1)K legs of length 4 or 5 at offset m, every m >= 0, K >= 1.
Offset-0 deals: length 4 from README Theorem 13.2 (own transcription of the tables);
length 5 from spiderEq5/rule5.py (Theorem 13.3).  Fattening (README 15.2): leg (x1..xL) at
offset mu and i in [-h,h] give (w*x1+i, w*x2+delta(i), w*x3+delta^2(i), ...), w = 2h+1, offset w*mu+h.
Usage: fatten.py L MMAX KMAX   (checks every m <= MMAX, K <= KMAX from the definition)"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "spiderEq5"))
from cpsat import check

def deal4(K):
    small = {1: [[4, 1, 3, 2]], 2: [[7, 1, 6, 2], [8, 5, 3, 4]], 3: [[10, 1, 9, 3], [11, 6, 2, 4], [12, 5, 8, 7]]}
    if K in small: return small[K]
    legs = []
    if K % 2 == 0:
        a = (K - 4) // 2
        for u in range(1, a + 1): legs.append([4*a+9+u, 2*u+2, 3*a+7+u, 3*a+6-u])
        for v in range(1, a + 2): legs.append([7*a+14+v, 2*v+1, 6*a+12+v, 6*a+12-v])
        mm = 8*a + 16
        legs += [[4*a+9, 2, 3*a+7, 5*a+10], [7*a+14, 1, 6*a+12, 3*a+6], [mm, mm//2, mm//4, mm//4+1]]
    else:
        a = (K - 5) // 2
        for u in range(1, a + 1): legs.append([7*a+19+u, 2*u+3, 6*a+16+u, 6*a+15-u])
        for v in range(1, a + 2): legs.append([4*a+11+v, 2*v+2, 3*a+9+v, 3*a+9-v])
        legs += [[7*a+17, 1, 6*a+15, 2], [7*a+18, 4*a+11, 2*a+6, 3], [7*a+19, 3*a+9, 5*a+13, 5*a+14],
                 [8*a+20, 2*a+5, 6*a+16, 2*a+7]]
    return legs

def deal5(K):
    from rule5 import deal
    return [x for (n, x) in deal(K)]

def fatten(legs, h):
    w = 2 * h + 1
    d = lambda x: -x - h if x <= 0 else h + 1 - x
    out = []
    for leg in legs:
        for i in range(-h, h + 1):
            e, new = i, []
            for x in leg:
                new.append(w * x + e); e = d(e)
            out.append(new)
    return out

if __name__ == "__main__":
    L, MM, KM = map(int, sys.argv[1:4])
    D = deal4 if L == 4 else deal5
    cnt = 0
    for K in range(1, KM + 1):
        base = D(K); assert check(L, 0, base), K
        for m in range(0, MM + 1):
            assert check(L, m, fatten(base, m)), (K, m); cnt += 1
    print(f"L={L}: {cnt} fattened blocks k=(2m+1)K, m<={MM}, K<={KM}: all valid")
