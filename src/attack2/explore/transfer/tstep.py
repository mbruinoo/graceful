"""E2: every buildable placement with m <= M edges (BFS from one edge by Lemma IC insertions),
every single transfer (pair x+y = f(u)+f(v), or one leaf 2x = f(u)+f(v)); is the result buildable?
usage: python3 tstep.py M  -> prints counts per m and per class of transfer, and examples.
Placements are stored as frozensets of (lo,hi) edges on labels 0..m.
"""
import sys, pickle, os
from collections import Counter, defaultdict

M = int(sys.argv[1])


def insertions(m, E):
    """All placements obtained from (m,E) by one leaf insertion."""
    out = []
    for g in range(0, m + 2):
        C = [b - a for a, b in E if a < g <= b - 0 and a < g and b >= g]  # crossing gap g: a < g <= b
        r = min(C) if C else m + 1
        if sorted(C) != list(range(r, m + 1)):
            continue
        f = lambda x: x + 1 if x >= g else x
        base = [(f(a), f(b)) for a, b in E]
        for h in (g - r, g + r - 1):
            if 0 <= h <= m:
                nh = f(h)
                e = (min(g, nh), max(g, nh))
                out.append(frozenset(base + [e]))
    return out


def build_levels(M):
    L = {1: {frozenset([(0, 1)])}}
    for m in range(1, M):
        nxt = set()
        for E in L[m]:
            nxt.update(insertions(m, E))
        L[m + 1] = nxt
    return L


def adj_of(E):
    A = defaultdict(list)
    for a, b in E:
        A[a].append(b); A[b].append(a)
    return A


def transfers(m, E):
    """Yield (kind, u, v, moved, newE)."""
    A = adj_of(E)
    for u in range(m + 1):
        leaves = [x for x in A[u] if len(A[x]) == 1]
        for i, x in enumerate(leaves):
            v = 2 * x - u
            if 0 <= v <= m and v != u and v != x:
                newE = (E - {(min(u, x), max(u, x))}) | {(min(v, x), max(v, x))}
                yield 'single', u, v, (x,), frozenset(newE)
            for y in leaves[i + 1:]:
                v = x + y - u
                if 0 <= v <= m and v not in (u, x, y):
                    newE = (E - {(min(u, x), max(u, x)), (min(u, y), max(u, y))}) | \
                           {(min(v, x), max(v, x)), (min(v, y), max(v, y))}
                    yield 'pair', u, v, (x, y), frozenset(newE)


def removable_set(m, E):
    A = adj_of(E); out = set()
    for g in range(m + 1):
        if len(A[g]) != 1: continue
        r = abs(g - A[g][0])
        C = [b - a for a, b in E if a < g < b]
        if sorted(C) == list(range(r + 1, m + 1)):
            out.add(g)
    return out


if __name__ == '__main__':
    L = build_levels(M)

    for m in range(1, M + 1):
        print('m', m, 'buildable placements', len(L[m]))
    for m in range(3, M + 1):
        cnt = Counter(); ex = {}
        for E in L[m]:
            R = removable_set(m, E)
            for kind, u, v, mv, F in transfers(m, E):
                ok = F in L[m]
                rem = all(x in R for x in mv)
                ends = (u in (0, m)) or (v in (0, m))
                key = (kind, 'movedRemovable' if rem else 'movedNotRem', 'end' if ends else 'inner', ok)
                cnt[key] += 1
                if not ok and key not in ex:
                    ex[key] = (sorted(E), u, v, mv, sorted(F))
        print('== m', m)
        tot = Counter()
        for k in sorted(cnt):
            print(' ', k, cnt[k])
            tot[k[3]] += cnt[k]
        print('  total preserved', tot[True], 'broken', tot[False])
        for k, e in sorted(ex.items()):
            print('  example', k, e)
