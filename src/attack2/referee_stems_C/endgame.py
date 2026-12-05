#!/usr/bin/env python3
"""Referee C: check the section-5 end game of REPORT.md independently.
Hubs at cells 1 and q=d+1; free cells 2..d and q+1..q+s; lengths s+d-1 down to 1 must each
join a hub to a free cell (each cell used once). Report for which (d,s) a completion exists,
and the range of leaf counts the hub at q can receive. Then combine with k, M:
d=k+2, s=2M-1-2k, hub at q (h1) needs M leaves, hub at 1 (h2) needs M-k more.
"""
import sys
from functools import lru_cache


def solve(d, s):
    q = d + 1
    top = q + s
    cells = list(range(2, d + 1)) + list(range(q + 1, top + 1))
    idx = {c: i for i, c in enumerate(cells)}
    Lmax = s + d - 1
    assert Lmax == len(cells)

    @lru_cache(None)
    def go(L, used):
        # returns set of possible counts for hub q
        if L == 0:
            return frozenset([0])
        res = set()
        for hub, inc in ((1, 0), (q, 1)):
            for c in (hub + L, hub - L):
                if c in idx and not (used >> idx[c]) & 1:
                    for r in go(L - 1, used | (1 << idx[c])):
                        res.add(r + inc)
        return frozenset(res)
    return go(Lmax, 0)


if __name__ == "__main__":
    MM = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    for M in range(1, MM + 1):
        line = []
        for k in range(0, M):
            d = k + 2; s = 2 * M - 1 - 2 * k
            r = solve(d, s)
            solv = bool(r)
            pred = (2 * M + 3) % d == 0 and (2 * M + 3) // d >= 3
            ok_counts = M in r  # hub at q gets exactly M; then hub 1 gets the rest = M-k automatically
            if solv != pred:
                print("MISMATCH divisibility M=%d k=%d" % (M, k))
            if solv or ok_counts:
                line.append("k=%d solvable%s qcounts=%s" % (k, " WITH COUNTS" if ok_counts else "", sorted(r)))
        print("M=%d:" % M, "; ".join(line) if line else "none")
