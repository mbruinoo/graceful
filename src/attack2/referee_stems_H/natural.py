#!/usr/bin/env python3
"""Referee H: claim (c) of explore/k3/REPORT.md, natural opening.

1. Full natural opening, searched directly on the original labels 0..m
   (hub at 0, its M leaves on m-M+1..m), all completions as growth
   placements; counts solutions (labelled, with sibling classes collapsed).
2. End game alone: hubs at cells 1 and q=k+3 (d=k+2), free cells 2..q-1 and
   q+1..q+s, s=2M-1-2k, lengths 1..2M-k; is it solvable ignoring leaf
   counts, and with counts (q needs M leaves, 1 needs M-k)?

usage: python3 natural.py [Mmax_full] [Mmax_endgame]
"""
import sys
sys.setrecursionlimit(10000)


def natural_full(M):
    m = 3 * M + 6
    # vertices: 'c', mids X,P,Y ; hubs HX,HP,HY ; leaves as counters
    # state: lab dict for named vertices, leaves left per hub
    used = [False] * (m + 1)
    lab = {'HX': 0, 'X': m - M}
    for l in range(m - M + 1, m + 1):
        used[l] = True
    used[0] = used[m - M] = True
    left = {'HX': 0, 'HP': M, 'HY': M}
    nbr = {'c': ['X', 'P', 'Y'], 'X': ['c', 'HX'], 'P': ['c', 'HP'], 'Y': ['c', 'HY'],
           'HX': ['X'], 'HP': ['P'], 'HY': ['Y']}
    sols = []

    def rec2(L):
        if L == 0:
            sols.append(dict(lab))
            return
        for v, a in list(lab.items()):
            for b in (a - L, a + L):
                if b < 0 or b > m or used[b]:
                    continue
                cands = [w for w in nbr[v] if w not in lab]
                if v == 'c':
                    mids = [w for w in cands if w in ('P', 'Y')]
                    cands = [w for w in cands if w not in ('P', 'Y')] + mids[:1]
                for w in cands:
                    lab[w] = b; used[b] = True
                    rec2(L - 1)
                    del lab[w]; used[b] = False
                if left.get(v, 0) > 0:
                    left[v] -= 1; used[b] = True
                    rec2(L - 1)
                    left[v] += 1; used[b] = False

    rec2(m - M - 1)
    return sols


def endgame(M, k, counts):
    d, q = k + 2, k + 3
    s = 2 * M - 1 - 2 * k
    cells = list(range(2, q)) + list(range(q + 1, q + s + 1))
    need = {1: M - k, q: M}
    used = set()

    def rec(L):
        if L == 0:
            return True
        for h in (1, q):
            if counts and need[h] == 0:
                continue
            for b in (h - L, h + L):
                if b in cells and b not in used:
                    used.add(b); need[h] -= 1
                    ok = rec(L - 1)
                    used.discard(b); need[h] += 1
                    if ok:
                        return True
        return False

    assert len(cells) == 2 * M - k
    return rec(2 * M - k)


def main():
    Mf = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    Me = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for M in range(1, Mf + 1):
        sols = natural_full(M)
        print(f"natural opening M={M}: {len(sols)} completions" + (f" {sols}" if sols else ""))
    bad = []
    for M in range(1, Me + 1):
        for k in range(0, M):
            d = k + 2
            pred = (2 * M + 3) % d == 0 and (2 * M + 3) // d >= 3
            got = endgame(M, k, False)
            gotc = endgame(M, k, True)
            if got != pred or gotc != (M == 3 and k == 1):
                bad.append((M, k, got, pred, gotc))
    print(f"end game, M=1..{Me}, all k<=M-1: mismatches with 'd | 2M+3, e>=3' "
          f"(no counts) or with 'only M=3,k=1' (counts): {bad}")


if __name__ == "__main__":
    main()
