#!/usr/bin/env python3
"""Coverage map of the window 2m+1 <= k <= 16m+7 (length-3 top blocks).
Odd k: explicit for every m (F1, family O).  Even k: explicit lines F2, L4, L6, L8, fattening
(offset-0 bases with an even number G >= 4 of legs; and, when 2m+1 = w(2mu+1) with w >= 3, mu >= 1,
w times any explicit block at offset mu), solver blocks from solved.json (each re-checked here).
Every block used is built and checked from the definition for m <= CHECKM.
Usage: coverage.py [MMAX] [CHECKM]"""
import sys, json, os
sys.dont_write_bytecode = True
from functools import lru_cache
from check import is_block
from fatten import fatten, BASE0
import families3b as F


@lru_cache(maxsize=None)
def explicit_ks(mu, kmax):
    """set of k <= kmax with an explicit block at offset mu (lines + fattening, recursively)."""
    ks = set(k for k in range(2 * mu + 1, kmax + 1) if F.explicit(mu, k) is not None)
    if mu >= 0:
        for G in range(3, kmax // (2 * mu + 1) + 1):   # offset-0 bases (Corollary 20.12), G >= 3
            ks.add((2 * mu + 1) * G)
        ks.add(2 * mu + 1)
    for w in range(3, 2 * mu + 2, 2):
        if (2 * mu + 1) % w == 0:
            nu = ((2 * mu + 1) // w - 1) // 2
            if nu >= 1:
                for k2 in explicit_ks(nu, kmax // w):
                    ks.add(w * k2)
    return frozenset(k for k in ks if k <= kmax)


def build(mu, k):
    """construct an explicit block at offset mu with k legs (mirrors explicit_ks)."""
    b = F.explicit(mu, k)
    if b is not None: return b
    if k % (2 * mu + 1) == 0 and k // (2 * mu + 1) in BASE0:
        return fatten(BASE0[k // (2 * mu + 1)], mu)
    for w in range(3, 2 * mu + 2, 2):
        if (2 * mu + 1) % w == 0 and k % w == 0:
            nu = ((2 * mu + 1) // w - 1) // 2
            if nu >= 1 and k // w in explicit_ks(nu, k // w):
                return fatten(build(nu, k // w), (w - 1) // 2)
    return None


if __name__ == "__main__":
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    CHECKM = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    db = json.load(open("solved.json")) if os.path.exists("solved.json") else {}
    tot = {"E": 0, "S": 0, ".": 0}
    print("even k only (every odd k in the window is explicit).  E explicit, S solver block, . unknown")
    for m in range(1, MMAX + 1):
        hi = 16 * m + 7
        ex = explicit_ks(m, hi)
        row = []
        for k in range(2 * m + 2, hi + 1, 2):
            if k in ex:
                c = "E"
                if m <= CHECKM:
                    blk = build(m, k)
                    assert blk is not None and is_block(m, k, blk), (m, k)
            elif f"{m},{k}" in db and is_block(m, k, db[f"{m},{k}"]):
                c = "S"
            else:
                c = "."
            tot[c] += 1; row.append(c)
        if m <= CHECKM:
            for k in range(2 * m + 1, hi + 1, 2):
                assert is_block(m, k, F.explicit(m, k))
        print(f"m={m:2d} k={2*m+2:3d}..{hi-1:3d}: " + "".join(row) + f"   ({row.count('E')} E, {row.count('S')} S, {row.count('.')} unknown)")
    print("totals over even k:", tot)
