"""Part A (4): for every rooted tree (R, r) on k vertices, does some graceful line of R admit Younso's arm r-x-y by
(S) insert x at r then y at x, each graceful, or (J1) both at once in adjacent slots; also (J2) both at once in any
two slots.  python3 rootedarm.py KMAX"""
import sys
from collections import defaultdict

def placements(m):
    """all graceful lines on m slots as edge lists (one bracket per length, forming a tree)"""
    out = []; par = list(range(m))
    def find(a):
        while par[a] != a: a = par[a]
        return a
    edges = []
    def rec(d):
        if d == 0: out.append(list(edges)); return
        for p in range(m - d):
            a, b = find(p), find(p + d)
            if a == b: continue
            par[a] = b; edges.append((p, p + d))
            rec(d - 1)
            edges.pop(); par[a] = a
    rec(m - 1); return out

def canon(adj, v, parent):
    return '(' + ''.join(sorted(canon(adj, w, v) for w in adj[v] if w != parent)) + ')'

def ok(edges, m):
    return len({abs(a - b) for a, b in edges}) == len(edges)

def sh(s, g): return s + (s >= g)

def test(edges, m, r):
    S = J1 = J2 = False
    for g in range(m + 1):          # x into gap g, attached to r
        e1 = [(sh(a, g), sh(b, g)) for a, b in edges]; rx = sh(r, g)
        e1.append((rx, g))
        if ok(e1, m + 1):
            for h in range(m + 2):
                e2 = [(sh(a, h), sh(b, h)) for a, b in e1]; xx = sh(g, h)
                if ok(e2 + [(xx, h)], m + 2): S = True; break
        if S: break
    for s1 in range(m + 2):
        for s2 in range(m + 2):
            if s1 == s2: continue
            lo, hi = min(s1, s2), max(s1, s2)
            f = lambda s: sh(sh(s, lo), hi)
            e2 = [(f(a), f(b)) for a, b in edges] + [(f(r), s1), (s1, s2)]
            if ok(e2, m + 2):
                if hi - lo == 1: J1 = True
                else: J2 = True
    return S, J1, J2

K = int(sys.argv[1])
total = 0
for k in range(1, K + 1):
    res = defaultdict(lambda: [False, False, False])
    P = placements(k) if k > 1 else [[]]
    for edges in P:
        adj = defaultdict(list)
        for a, b in edges: adj[a].append(b); adj[b].append(a)
        for r in range(k):
            c = canon(adj, r, -1)
            cur = res[c]
            if cur[0] and cur[1] and cur[2]: continue
            S, J1, J2 = test(edges, k, r)
            cur[0] |= S; cur[1] |= J1; cur[2] |= J2
    n = len(res); total += n
    noS = sum(1 for v in res.values() if not v[0]); noY = sum(1 for v in res.values() if not (v[0] or v[1]))
    noAll = sum(1 for v in res.values() if not (v[0] or v[1] or v[2]))
    print(f"k={k}: rooted types {n} (cumulative {total}); no successive insert {noS}; "
          f"no witness for Younso's two rules (S or J1) {noY}; none even with separated joint insert {noAll}", flush=True)
    for c, v in res.items():
        if not (v[0] or v[1]): print('   no S/J1 witness:', c, 'separated joint works' if v[2] else 'nothing works')
