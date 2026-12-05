#!/usr/bin/env python3
"""Referee D: brute-force count of *layered* centre-0 graceful labellings of
S(J,2,M): centre 0, mids = top J labels, leaf lengths exactly 1..JM.
The growth (decreasing) condition is NOT imposed, so a zero count here is
stronger than the report's claim needs.  Also tests the two identities
sum(hubs) = J^2 and sum(lengths of leaves below their hub) = J(J-1)/4.

Usage: python3 layered_brute.py J M
"""
import sys
from itertools import combinations


def mids_ok(J, M, H):
    # mids JM+J+1..m must match hubs with mid-hub lengths JM+1..JM+J (bijection)
    mids = list(range(J*M + J + 1, J*M + 2*J + 1))
    need = set(range(J*M + 1, J*M + J + 1))
    Hs = sorted(H)

    def go(k, used, lens):
        if k == J:
            return 1
        c = 0
        for j, mu in enumerate(mids):
            if used >> j & 1:
                continue
            d = mu - Hs[k]
            if d in need and d not in lens:
                c += go(k + 1, used | 1 << j, lens | {d})
        return c
    return go(0, 0, frozenset())


def leaves(J, M, H):
    """count ways to hang M leaves on each hub with lengths exactly 1..JM;
    yields (count, set of 'below' sums seen)."""
    rest = [x for x in range(1, J*M + J + 1) if x not in H]
    Hs = sorted(H)
    cnt = [0]
    below = set()
    load = {h: 0 for h in Hs}
    used = set()

    def go(k, bsum):
        if k == len(rest):
            cnt[0] += 1
            below.add(bsum)
            return
        l = rest[k]
        for h in Hs:
            if load[h] == M:
                continue
            d = abs(l - h)
            if d in used or d > J*M:
                continue
            used.add(d); load[h] += 1
            go(k + 1, bsum + (d if l < h else 0))
            used.discard(d); load[h] -= 1
    go(0, 0)
    return cnt[0], below


def main():
    J, M = int(sys.argv[1]), int(sys.argv[2])
    total = 0
    hubsums = set()
    belows = set()
    for H in combinations(range(1, J*M + J + 1), J):
        a = mids_ok(J, M, H)
        if not a:
            continue
        b, bl = leaves(J, M, H)
        if b:
            total += a * b
            hubsums.add(sum(H))
            belows |= bl
    print("J=%d M=%d layered labellings=%d hub sums=%s below sums=%s (J^2=%d, J(J-1)/4=%s)"
          % (J, M, total, sorted(hubsums), sorted(belows), J*J, J*(J-1)/4))


main()
