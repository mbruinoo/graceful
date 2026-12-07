#!/usr/bin/env python3
"""Displacement sets.  A set D of n distinct integers is *realizable* if some permutation phi of [0, n-1] has
{phi(v) - v} = D.  Design 1 (REPORT.md): a block of a legs of length 2 and b legs of length 3, a + b = 2m+1,
comes from a partition [-m, m] = D3 + D2 with |D3| = b, |D2| = a, both realizable.
Usage: disp.py M   -- for m <= M and every b, does some partition exist (exhaustive)."""
import sys
from itertools import combinations
sys.dont_write_bytecode = True


def realize(D):
    """Return a permutation phi (list) of [0,n-1] with displacement set D, or None."""
    D = sorted(D); n = len(D)
    if sum(D) != 0 or (n and (max(D) > n - 1 or min(D) < -(n - 1))): return None
    phi = [None] * n; hit = [False] * n; usedd = [False] * n

    def go(v):
        if v == n: return True
        for i, d in enumerate(D):
            if usedd[i]: continue
            y = v + d
            if 0 <= y < n and not hit[y]:
                usedd[i] = hit[y] = True; phi[v] = y
                if go(v + 1): return True
                usedd[i] = hit[y] = False
        return False
    return phi if go(0) else None


if __name__ == "__main__":
    M = int(sys.argv[1])
    for m in range(0, M + 1):
        full = list(range(-m, m + 1)); row = []
        for b in range(0, 2 * m + 2):
            ok = None
            for D3 in combinations(full, b):
                if sum(D3) != 0: continue
                D2 = [d for d in full if d not in D3]
                if realize(D3) is not None and realize(D2) is not None: ok = D3; break
            row.append("+" if ok is not None else "-")
        print(m, "".join(row), flush=True)
