# H1: from a placement q of T0, can leaf insertions (Lemma LR) put exactly one new leaf on every vertex of q?
# State: tuple of edges (lo,hi) indexed by length, plus a 'need' bitmask over current labels.
import sys, itertools
from functools import lru_cache
def placements(n):
    m = n - 1
    def rec(d, a, uf):
        if d == 0:
            yield a; return
        for lo in range(0, m - d + 1):
            hi = lo + d
            def f(x):
                while uf[x] != x: x = uf[x]
                return x
            x, y = f(lo), f(hi)
            if x == y: continue
            uf2 = list(uf); uf2[x] = y
            a2 = dict(a); a2[d] = lo
            yield from rec(d - 1, a2, uf2)
    for a in rec(m, {}, list(range(n))):
        yield tuple(a[d] for d in range(1, m + 1))  # a[d-1] = lower end of bracket d
def inserts(a):
    m = len(a)
    for g in range(0, m + 2):
        cross = [d for d in range(1, m + 1) if a[d-1] <= g - 1 and a[d-1] + d >= g]
        r = m + 1 - len(cross)
        if cross and min(cross) != r: continue
        for t in (g - r, g + r - 1):
            if t < 0 or t > m or (t == g - r and t == g + r - 1 and False): continue
            b = [0] * (m + 1)
            for d in range(1, m + 1):
                L = d + 1 if d >= r else d
                b[L-1] = a[d-1] + 1 if a[d-1] >= g else a[d-1]
            tn = t + 1 if t >= g else t
            b[r-1] = min(tn, g)
            yield g, r, t, tuple(b)
        # note: if g-r == g+r-1 impossible (parity)
@lru_cache(maxsize=None)
def solve(a, need):   # need: bitmask over current labels 0..m
    if need == 0: return True
    for g, r, t, b in inserts(a):
        if need >> t & 1:
            # relabel need: labels >= g shift up; new label g not needed
            low = need & ((1 << g) - 1); high = need >> g
            nn = (low | (high << (g + 1))) & ~(1 << (t + 1 if t >= g else t))
            if solve(b, nn): return True
    return False
def canon_edges(a):
    import networkx as nx
    return nx.Graph([(a[d-1], a[d-1] + d) for d in range(1, len(a) + 1)])
if __name__ == '__main__':
    import networkx as nx
    for n0 in range(2, int(sys.argv[1]) + 1):
        bytree = {}
        tot = ok = 0
        for a in placements(n0):
            G = canon_edges(a); key = nx.weisfeiler_lehman_graph_hash(G)
            # WL hash is exact for trees? not guaranteed; use our canon
            from scan2 import canon
            key = canon(G)
            res = solve(a, (1 << n0) - 1)
            tot += 1; ok += res
            bytree.setdefault(key, [0, 0]); bytree[key][0] += 1; bytree[key][1] += res
        nt = len(bytree); some = sum(1 for v in bytree.values() if v[1] > 0); allp = sum(1 for v in bytree.values() if v[1] == v[0])
        print(f'n0={n0}: placements {tot}, corona-completable {ok}; trees {nt}, with some completable placement {some}, with all placements completable {allp}')
        sys.stdout.flush()
