"""Smallest members of the family (Theorem 2 pairs, armless nodes, at most one end piece) that lie in none of the
classes whose conditions could be read.  Every filter errs on the side of 'known'.  python3 smallest.py"""
from itertools import combinations_with_replacement as cwr
from functools import lru_cache
from ref import *

def parts(n, k, lo=1):
    if k == 0: return [()] if n == 0 else []
    return [(a,)+r for a in range(lo, n//k+1) for r in parts(n-a, k-1, a)]
@lru_cache(None)
def pairs(n):                       # Theorem 2 pairs with n nodes, at or above the bound
    out = []
    for m in range(1, 4):
        for sa in range(m, n):
            for sb in range(m, n-sa):
                L = n-2-2*m-sa-sb
                if L < 0: continue
                for A in parts(sa, m):
                    for B in parts(sb, m):
                        g = gmm([(0, A), (0, B)])[0]; k1, k2 = sb//g-m, sa//g-m
                        out += [((k1+i, A), (k2+L-k1-k2-i, B)) for i in range(L-k1-k2+1)]
    return out
@lru_cache(None)
def seqs(n, left):                  # spines made of pairs and armless nodes, n nodes
    if n == 0: return [()]
    out = []
    for k in range(1, n+1):
        head = [((k-1, ()),)] + pairs(k)
        for r in seqs(n-k, left): out += [h+r for h in head]
    return out
def ends(n):
    return [((K, A),) for m in range(1, 4) for s in range(m, n) for A in parts(s, m) for K in [n-1-m-s] if K >= (0 if m == 1 else 5*m-4)]

def unmatched(spec):                # nodes missed by a largest matching (leaves first)
    n, e = bare(spec); adj = [set() for _ in range(n)]
    for u, v in e: adj[u].add(v); adj[v].add(u)
    miss = 0; alive = set(range(n))
    while alive:
        v = next((v for v in alive if len(adj[v]) == 1), None)
        if v is None: miss += len(alive); break
        w = next(iter(adj[v]))
        for z in (v, w):
            for y in adj[z]: adj[y].discard(z)
            adj[z] = set(); alive.discard(z)
    return miss

def known(sp):
    r = len(sp)
    if not (sp[0][1] and sp[-1][1]): return "central path"      # keep the unique central path (Mishra-Panigrahi) = the spine
    if r <= 4: return "diameter <= 7 (Wang-Yang-Hsu-Cheng)"
    deg = [K+len(A)+(i > 0)+(i < r-1) for i, (K, A) in enumerate(sp)]
    if max(deg+[a+1 for _, A in sp for a in A]) <= 3: return "degree 3 (Younso)"
    if unmatched(sp) <= 1: return "matching (Morgan, Broersma-Hoede, Krop)"
    if all(d % 2 == 0 for d in deg[:-1]) or all(d % 2 == 0 for d in deg[1:]): return "even spine (Wang et al., Mishra-Panigrahi)"
    if len({a for _, A in sp for a in A} | {0 for K, _ in sp if K}) <= 2: return "two kinds of branch (Ng, Chen-Lu-Yeh)"
    for q in (sp, sp[::-1]):
        if all(q[i][1] == q[i+1][1] for i in range(0, r-1, 2)): return "pairwise similar / balanced (Ghosh, Barrientos)"
        if len(q[-1][1]) >= 2 and all(len(A) >= 4 for _, A in q[:-1]): return "pairwise linked (Ghosh)"
    return None

def build(sp):                      # a plan and a checked labelling
    def go(i):
        if i == len(sp): return []
        if not sp[i][1]:
            t = go(i+1)
            if t is not None: return [star(sp[i][0])]+t
        if i+1 < len(sp) and sp[i][1] and len(sp[i][1]) == len(sp[i+1][1]):
            try: h = theorem2([(sp[i][0], sp[i][1]), (sp[i+1][0], sp[i+1][1])])
            except AssertionError: h = None
            t = h and go(i+2)
            if t is not None and h: return [h]+t
        if i == len(sp)-1 and sp[i][1] and (len(sp[i][1]) == 1 or sp[i][0] >= 5*len(sp[i][1])-4): return [("end", end_piece(*sp[i]))]
        return None
    p = go(0)
    if p and p[-1][0] == "end": return nest(p[:-1], p[-1][1]), False
    return nest(p), True

got = {}
for n in range(10, 24):
    seen = {}
    for sp in seqs(n, 0) if n <= 21 else []:
        seen.setdefault(min(sp, sp[::-1]), sp)
    for k in range(3, n):            # with an end piece
        if n <= 21:
            for e in ends(k):
                for s in seqs(n-k, 0): seen.setdefault(min(s+e, (s+e)[::-1]), s+e)
    for name, test in (("cut", lambda s, a: a), ("graceful", lambda s, a: True), ("every spine node armed", lambda s, a: all(A for _, A in s)), ("armed and cut", lambda s, a: a and all(A for _, A in s)),
                       ("a node of degree 5 or more", lambda s, a: max(K+len(A)+2-(i in (0, len(s)-1)) for i, (K, A) in enumerate(s)) >= 5 or max((a+1 for _, A in s for a in A)) >= 5)):
        if name in got: continue
        hits = []
        for s in seen.values():
            if known(s) is None:
                lab, a = build(list(s))
                if test(s, a): check(list(s), lab, a); hits.append((s, lab))
        if hits: got[name] = n; print(f"{name}: smallest {n} nodes, {len(hits)} of them; first {hits[0][0]}\n   edges {sorted(hits[0][1][1], key=lambda p: -abs(p[0]-p[1]))}", flush=True)
    if len(got) == 5: break
ex = [(1, (1,)), (2, (2,)), (4, (2,)), (0, (4,)), (2, (1,)), (2, (3,))]
lab, a = build(ex); check(ex, lab, a); print("the write-up's 36-node example:", lab[0], "nodes, right, cut", a, "; known class:", known(tuple(ex)))
