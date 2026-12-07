#!/usr/bin/env python3
"""Punctured-window permutations from affine piece families (found by cpfam.py).
FAM[res] = list of runs (ue, ve, ud, vd): with m = 4a+res and R = [1,2m+1] minus {m+1} listed increasingly,
run p is R[E_{p-1}+1 .. E_p] (E_p = ue*a+ve, 1-based) and tau(r) = r + ud*a + vd there.
Valid when tau permutes R and the sums r + tau(r) are [m+2,3m+2] minus {2m+2}.
Then sigma(r) = 2m+2 - tau(r) permutes R with jumps r - sigma(r) = [-m,m] minus {0}.
Usage: pwfam.py AMAX"""
import sys
FAM = {
    0: [(2, -2, 6, 3), (2, -1, 4, 2), (4, -2, 0, 2), (4, 0, 2, 3), (5, 1, -4, -1), (6, 1, 0, -2), (7, 0, -2, -1), (8, 0, -6, 0)],
    1: [(1, 0, 4, 2), (1, 1, 4, 2), (2, 1, 2, -1), (2, 2, 6, 1), (4, 1, 4, 0), (4, 2, 4, -1), (5, 1, -2, -2), (6, 0, 0, 1), (8, 1, -6, -1), (8, 2, -4, -2)],
    2: [(1, 0, 4, 3), (2, 0, 2, 2), (4, 2, 4, 3), (5, 3, -2, -4), (6, 2, 0, 0), (7, 2, -6, -3), (7, 3, -2, 0), (7, 5, -4, -4), (8, 4, -6, -6)],
    3: [(2, 2, 6, 5), (3, 2, 2, 2), (4, 3, -2, -1), (5, 4, -4, -4), (6, 5, 0, -1), (8, 6, -4, -4)],
}

def tau(m):
    res = m % 4; a = m // 4
    if res not in FAM: return None
    R = [r for r in range(1, 2 * m + 2) if r != m + 1]
    t = {}; prev = 0
    for (ue, ve, ud, vd) in FAM[res]:
        E = ue * a + ve
        if not (prev <= E <= len(R)): return None
        for i in range(prev, E): t[R[i]] = R[i] + ud * a + vd
        prev = E
    return t if prev == len(R) else None

def valid(m, t):
    R = [r for r in range(1, 2 * m + 2) if r != m + 1]
    if t is None or sorted(t) != R or sorted(t.values()) != R: return False
    S = sorted(r + t[r] for r in R)
    return S == [v for v in range(m + 2, 3 * m + 3) if v != 2 * m + 2]

def sigma(m):
    t = tau(m)
    return {r: 2 * m + 2 - t[r] for r in t} if valid(m, t) else None

if __name__ == "__main__":
    A = int(sys.argv[1])
    for res in sorted(FAM):
        good = [a for a in range(0, A + 1) if valid(4 * a + res, tau(4 * a + res))]
        bad = [a for a in range(0, A + 1) if a not in good]
        print(f"m = 4a+{res}: valid for a in {good[:3]}...{good[-1:]} ({len(good)} values); invalid a: {bad[:10]}")
