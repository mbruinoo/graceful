#!/usr/bin/env python3
"""Exhaustive list of top blocks at offset m with k legs (small k), and which (split, excess) pairs occur.
Used to test whether the lowest stored class blocks of topblock4 are the lowest that exist (m = 1).
Search: graph form.  Pick the outer set O; every outer o gets an out-neighbour x in O (a permutation) and a
sign: sum leg (inner o+x) or difference leg (inner o-x, needs o-x > x).  Inners must be the complement of O."""
import sys
from itertools import combinations
sys.path.insert(0, __import__('os').path.dirname(__file__))
from ref import valid, all_splits

def blocks(m, k):
    lab = list(range(m + 1, m + 2 * k + 1))
    for O in combinations(lab, k):
        I = set(lab) - set(O); Ol = list(O)
        def dfs(i, freeX, usedI, legs):
            if i == k:
                yield list(legs); return
            o = Ol[i]
            for x in list(freeX):
                for u in (o + x, o - x):
                    if u in I and u not in usedI and abs(u - o) < u and (u == o + x or o - x > x):
                        freeX.remove(x); usedI.add(u); legs.append((u, o))
                        yield from dfs(i + 1, freeX, usedI, legs)
                        legs.pop(); usedI.discard(u); freeX.add(x)
        yield from dfs(0, set(O), set(), [])

if __name__ == '__main__':
    m = int(sys.argv[1]); K = int(sys.argv[2])
    for k in range(2 * m + 1, K + 1):
        seen = set(); cnt = 0
        for L in blocks(m, k):
            assert valid(m, L) is True
            cnt += 1
            top = m + 2 * k
            for T in all_splits(m, L):
                if T < top: seen.add((T, top - 2 * T))
        print(f"m={m} k={k}: {cnt} blocks; (split T, excess e) with T < top: {sorted(seen)}", flush=True)
