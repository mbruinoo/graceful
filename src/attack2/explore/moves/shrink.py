"""Add a bundle, then remove.  Base: a graceful tree T with m edges.  Hang k = 2m+1 two-edge legs at label 0 using a
top block (found by search).  Then remove pieces by deleting cells and closing up (a leaf: one cell; a pendant
two-edge leg: two cells), keeping every intermediate labelling graceful.  Report, for each j, whether T + j legs at
that vertex is reached this way.   usage: shrink.py "<edges of T as label pairs>" """
import sys, itertools
T = list(map(int, sys.argv[1].split())); T = list(zip(T[::2], T[1::2])); m = len(T); k = 2*m+1; N = 2*k
def blocks():
    labs = list(range(m+1, m+N+1)); out = []
    def rec(used_l, used_d, legs):
        if len(legs) == k: out.append(list(legs)); return len(out) >= 40
        x1 = max(l for l in labs if l not in used_l)          # top free label must be a first label (its length is itself)
        for x2 in labs:
            if x2 in used_l or x2 == x1: continue
            d = x1 - x2
            if d < m+1 or d >= x1 or d in used_d or x1 in used_d or d == x1: continue
            if rec(used_l | {x1, x2}, used_d | {x1, d}, legs + [(x1, x2)]): return True
        return False
    rec(frozenset(), frozenset(), []); return out
def canon(E):
    n = len(E) + 1; a = tuple(sorted(tuple(sorted(e)) for e in E)); b = tuple(sorted(tuple(sorted((n-1-x, n-1-y))) for x, y in E)); return min(a, b)
def graceful(E): return sorted(abs(x-y) for x, y in E) == list(range(1, len(E)+1))
def removals(E):
    n = len(E) + 1; adj = {}
    for x, y in E: adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    def drop(cells):
        F = [(x - sum(c < x for c in cells), y - sum(c < y for c in cells)) for x, y in E if x not in cells and y not in cells]
        return F if graceful(F) else None
    for v in adj:
        if len(adj[v]) == 1:
            F = drop({v});
            if F: yield F
            w = adj[v][0]
            if len(adj[w]) == 2:
                F = drop({v, w})
                if F: yield F
def shape(E):   # (base intact?, number of pendant two-edge legs at root) -- root = image of base label 0 tracked separately
    return len(E)
best = {}
for blk in blocks():
    E0 = T + [e for x1, x2 in blk for e in ((0, x1), (x1, x2))]
    assert graceful(E0)
    seen = {canon(E0)}; frontier = [E0]
    while frontier:
        nxt = []
        for E in frontier:
            for F in removals(E):
                c = canon(F)
                if c not in seen: seen.add(c); nxt.append(F)
        frontier = nxt
    # classify by isomorphism type "T + j two-edge legs at root": use a cheap invariant = (edges, sorted degree seq, leaf count)
    for c in seen:
        n = len(c) + 1; deg = [0]*n
        for x, y in c: deg[x] += 1; deg[y] += 1
        best.setdefault(len(c), set()).add(tuple(sorted(deg)))
def target(j):
    E = T + [e for i in range(j) for e in ((0, 100+2*i), (100+2*i, 101+2*i))]; d = {}
    for x, y in E: d[x] = d.get(x, 0) + 1; d[y] = d.get(y, 0) + 1
    return tuple(sorted(d.values()))
print(f"base m={m}, bundle k={k}; blocks tried {len(blocks())}")
for j in range(k, -1, -1):
    print(f"  T + {j} legs: degree sequence reached = {target(j) in best.get(m+2*j, set())}")
