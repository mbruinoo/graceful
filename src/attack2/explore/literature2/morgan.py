"""Re-implementation of D. Morgan's Skolem-sequence algorithm (MSc thesis,
Memorial Univ. 2001, Ch. 1 Sec. 1, proof of Thm 1.9), from the thesis text.
Positions 0..2n-1; Skolem pairs are edges of lengths 1..n; edges n+1..2n-1 are
"maximal connections" ({0,i} if i>n else {i,2n-1}) chosen by tracing
secondary orbits. Then test: tree? graceful? Horton's condition (some root
with lengths strictly decreasing away from it)? isomorphic to a spider S(J,2,1)?
Usage: python3 morgan.py NMAX
"""
import sys, os
MODE = os.environ.get('MODE', 'top')
sys.setrecursionlimit(10000)

def skolem(n):
    N = 2 * n; s = [0] * N
    def rec(k):
        if k == 0:
            yield list(s); return
        for a in range(N - k):
            if s[a] == 0 and s[a + k] == 0:
                s[a] = s[a + k] = k
                yield from rec(k - 1)
                s[a] = s[a + k] = 0
    yield from rec(n)

def morgan(s):
    N = len(s); n = N // 2; top = N - 1
    comp = lambda i: top - i
    pos = {}
    for i, v in enumerate(s): pos.setdefault(v, []).append(i)
    partner = lambda i: [j for j in pos[s[i]] if j != i][0]
    fs = lambda i: partner(comp(i))          # s_j = s_{comp i}, j != comp i
    fp = lambda i: comp(partner(i))          # s_{comp j} = s_i
    edges = set(frozenset(p) for p in pos.values())
    def maxc(i):
        edges.add(frozenset((0, i)) if i > n else frozenset((i, top)))
    def orbit(i, f):
        o = [i]; j = f(i)
        while j != i: o.append(j); j = f(j)
        return o
    traced = set()
    # Step 1
    v = n; hit = None
    while True:
        v = fs(v)
        if v == n: break
        if v in (0, top):
            maxc(v); hit = v; break
        maxc(v)
    if hit is not None:
        w = comp(hit)
        while True:
            w = fp(w)
            if w == n - 1: break
            maxc(w)
    for x in orbit(n, fs) + orbit(n - 1, fs): traced.add(x)
    removed = None
    # Step 2
    for i in range(N):
        if i in traced: continue
        oi = orbit(i, fs); oc = orbit(comp(i), fs)
        # Morgan: choose i, trace O_s(comp i). If the traced orbit holds 0, remove the
        # matching edge at 2n-1 (value l) and add {n, n+l}; if it holds 2n-1, the same
        # with 0 and 2n-1 switched (remove the edge at 0, add {n-1, n-1-l}).
        tr = oc if (0 in oc or top in oc or not (0 in oi or top in oi)) else oi
        if MODE == 'top' and (0 in oi or 0 in oc): tr = oi if 0 in oi else oc
        if MODE == 'bot' and (0 in oi or 0 in oc): tr = oc if 0 in oi else oi
        for x in tr: maxc(x)
        if 0 in tr:
            l = s[top]; edges.discard(frozenset((top, partner(top))))
            edges.add(frozenset((n, n + l))); removed = l
        elif top in tr:
            l = s[0]; edges.discard(frozenset((0, partner(0))))
            edges.add(frozenset((n - 1, n - 1 - l))); removed = l
        for x in oi + oc: traced.add(x)
    return edges, removed

def is_graceful_tree(edges, V):
    if len(edges) != V - 1: return False
    lens = sorted(abs(a - b) for a, b in map(tuple, edges))
    if lens != list(range(1, V)): return False
    par = list(range(V))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in map(tuple, edges):
        ra, rb = f(a), f(b)
        if ra == rb: return False
        par[ra] = rb
    return True

def horton_roots(edges, V):
    adj = {v: [] for v in range(V)}
    for a, b in map(tuple, edges): adj[a].append(b); adj[b].append(a)
    roots = []
    for r in range(V):
        ok = True; st = [(r, -1, 10**9)]
        while st and ok:
            v, p, last = st.pop()
            for w in adj[v]:
                if w == p: continue
                L = abs(v - w)
                if L >= last: ok = False; break
                st.append((w, v, L))
        if ok: roots.append(r)
    return roots, adj

def is_spider_3legs(adj, V):
    # S(J,2,1): one vertex of degree J>=3, all others deg <=2, all legs length 3
    big = [v for v in adj if len(adj[v]) > 2]
    if len(big) != 1: return False
    c = big[0]
    for w in adj[c]:
        p, v, L = c, w, 1
        while len(adj[v]) == 2:
            p, v = v, [x for x in adj[v] if x != p][0]; L += 1
        if L != 3: return False
    return True

if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for n in range(4, NMAX + 1):
        if n % 4 not in (0, 1): continue
        tot = good = hort = hortpm = pm = spider = 0; ex = None
        for s in skolem(n):
            edges, removed = morgan(s)
            tot += 1
            if not is_graceful_tree(edges, 2 * n): continue
            good += 1
            roots, adj = horton_roots(edges, 2 * n)
            if removed is None: pm += 1
            if roots:
                hort += 1
                if removed is None: hortpm += 1
            elif ex is None: ex = (s, sorted(tuple(sorted(e)) for e in edges))
            if is_spider_3legs(adj, 2 * n): spider += 1
        print(f"n={n}: Skolem seqs {tot}, graceful trees produced {good}, "
              f"perfect-matching case {pm} (Horton-OK {hortpm}), "
              f"2n-2 case {good-pm} (Horton-OK {hort-hortpm}), 3-leg spiders {spider}")
        if ex: print("  first failure of Horton condition:", ex)
