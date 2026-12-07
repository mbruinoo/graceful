"""One-gap move with leaf filler.  For every graceful labelling g of every tree with m edges and every vertex u:
open a gap of w = a + 2b cells at p (labels >= p shift up by w) and hang a leaves and b two-edge legs at u using
exactly the gap cells, result graceful.  For each rooted tree (T, u) record which (a, b) work from SOME labelling.
usage: gapfill.py mmax"""
import sys, itertools
def labellings(m):
    # one bracket {x, x+l} per length l = 1..m, acyclic
    out = []
    def rec(l, E, comp):
        if l == 0: out.append(list(E)); return
        for x in range(0, m - l + 1):
            y = x + l
            if comp[x] == comp[y]: continue
            c2 = [comp[x] if c == comp[y] else c for c in comp]
            rec(l - 1, E + [(x, y)], c2)
    rec(m, [], list(range(m + 1))); return out
def rooted(E, u, n):
    adj = [[] for _ in range(n)]
    for x, y in E: adj[x].append(y); adj[y].append(x)
    def enc(v, par): return "(" + "".join(sorted(enc(w, v) for w in adj[v] if w != par)) + ")"
    return enc(u, -1)
def works(E, m, u, p, a, b):
    w = a + 2*b; M = m + w
    sh = lambda x: x + w if x >= p else x
    used = set()
    for x, y in E:
        d = abs(sh(x) - sh(y))
        if d in used: return False
        used.add(d)
    free = set(range(1, M + 1)) - used; U = sh(u); cells = list(range(p, p + w))
    # choose leaves (cells whose distance to U is free), then legs
    def rec(cs, free, a, b):
        if not cs: return True
        c = cs[0]; d = abs(c - U)
        if a and d in free and rec(cs[1:], free - {d}, a - 1, b): return True
        if b:
            for c2 in cs[1:]:
                e = abs(c - c2)
                if e not in free: continue
                rest = [x for x in cs[1:] if x != c2]
                for f in (c, c2):
                    d1 = abs(f - U)
                    if d1 in free and d1 != e and rec(rest, free - {d1, e}, a, b - 1): return True
        return False
    return rec(cells, free, a, b)
PAIRS = [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (0, 3), (1, 3)]
for m in range(3, int(sys.argv[1]) + 1):
    ok = {}
    for E in labellings(m):
        for u in range(m + 1):
            r = rooted(E, u, m + 1); s = ok.setdefault(r, set())
            for ab in PAIRS:
                if ab in s: continue
                if any(works(E, m, u, p, *ab) for p in range(0, m + 2)): s.add(ab)
    print(f"m={m} ({m+1} vertices): rooted trees {len(ok)}; fail counts " + "  ".join(f"a={a},b={b}:{sum(1 for s in ok.values() if (a,b) not in s)}" for a, b in PAIRS), flush=True)
