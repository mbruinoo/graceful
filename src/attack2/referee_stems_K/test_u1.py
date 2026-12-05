"""Lemma U0 and Lemma U1 on ALL centre-0 growth placements of small bananas.

For every seam (p,tau), every multiset of k<=KMAX hubs (repeats allowed) and every
pair of bijections sigma, pi with pi-sigma = b-c, insert and check:
  growth placement; (p,tau) and (p+k,tau+k) are seams; old seams p'<p stay,
  p'>p move to (p'+k,tau'+k).  Also: hubs with mid <= p always break growth.
"""
import sys
from itertools import combinations_with_replacement as cwr, permutations
from core import *


def placements(sizes):
    J = len(sizes)
    m = 2 * J + sum(sizes)
    mid = [None] * J; hub = [None] * J; lv = [[] for _ in range(J)]
    used = [False] * (m + 1); used[0] = True
    out = []

    def rec(l):
        if l == 0:
            out.append([[mid[i], hub[i], list(lv[i])] for i in range(J)])
            return
        cands = []
        seen = set()
        for i in range(J):  # centre -> mid
            if mid[i] is None and sizes[i] not in seen:
                seen.add(sizes[i]); cands.append(('m', i, 0))
        for i in range(J):
            if mid[i] is not None and hub[i] is None:
                cands.append(('h', i, mid[i]))
            if hub[i] is not None and len(lv[i]) < sizes[i]:
                cands.append(('l', i, hub[i]))
        for kind, i, x in cands:
            for y in (x - l, x + l):
                if 0 <= y <= m and not used[y]:
                    used[y] = True
                    if kind == 'm': mid[i] = y
                    elif kind == 'h': hub[i] = y
                    else: lv[i].append(y)
                    rec(l - 1)
                    used[y] = False
                    if kind == 'm': mid[i] = None
                    elif kind == 'h': hub[i] = None
                    else: lv[i].pop()
    rec(m)
    return out


def bijections(d):
    """all (sigma, pi) on [1,k] with pi[i]-sigma[i] = d[i]."""
    k = len(d)
    for sig in permutations(range(1, k + 1)):
        pi = [sig[i] + d[i] for i in range(k)]
        if sorted(pi) == list(range(1, k + 1)):
            yield list(sig), pi


if __name__ == "__main__":
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    vecs = [(1, 1, 1), (2, 1, 1), (2, 2, 1), (3, 1, 1), (2, 2, 2), (3, 2, 1), (1, 1, 1, 1),
            (2, 1, 1, 1), (2, 2, 1, 1), (3, 3, 1), (4, 1, 1), (1, 1, 1, 1, 1), (2, 1, 1, 1, 1),
            (2, 2), (3, 1), (3, 3), (4, 2)]
    NP = NS = NI = NBAD = 0
    for sizes in vecs:
        PL = placements(list(sizes))
        J = len(sizes)
        for P in PL:
            assert check(P, sizes) is None
            NP += 1
            S = seams(P)
            for (p, tau) in S:
                NS += 1
                c = p - tau
                q = sum(1 for s in P if s[0] <= p)
                assert c == J - q, "U0"
                elig = [s[1] for s in P if s[0] > p]
                inel = [s[1] for s in P if s[0] <= p]
                for k in range(1, KMAX + 1):
                    for hubs in cwr(sorted(elig), k):
                        d = [b - c for b in hubs]
                        for sig, pi in bijections(d):
                            Q = insert(P, p, tau, list(hubs), sig, pi)
                            newsizes = [len(s[2]) for s in Q]
                            assert check(Q, newsizes) is None, (P, p, hubs)
                            S2 = set(seams(Q))
                            assert (p, tau) in S2 and (p + k, tau + k) in S2
                            for (pp, tt) in S:
                                if pp < p: assert (pp, tt) in S2
                                if pp > p: assert (pp + k, tt + k) in S2
                            NI += 1
                # a hub with mid <= p: insertion must break growth
                for b in inel:
                    d = [b - c]
                    if 1 <= 1 + d[0] <= 1:
                        # k=1 needs b = c; do it by hand without the mid assertion
                        sh = lambda x: x if x <= p else x + 1
                        Q = [[sh(a), sh(h), [sh(l) for l in L]] for a, h, L in P]
                        for s in Q:
                            if s[1] == b:
                                s[2] = s[2] + [p + 1]
                        assert check(Q) == "growth"
                        NBAD += 1
    print("U0/U1: %d placements, %d seams, %d insertions (k<=%d) all valid; %d mid<=p cases all break growth"
          % (NP, NS, NI, KMAX, NBAD))
