"""Dump one-gap solutions with u at label X (default 0): for graceful labellings on m edges, k legs,
print working p and one leg solution, as rail pictures.  usage: dump.py m k [X] [maxprint] [filter]"""
import sys, itertools
from functools import lru_cache
def gracefuls(m):
    out = []
    def rec(L, comp, edges):
        if L == 0: out.append(sorted(edges)); return
        for a in range(0, m-L+1):
            b = a+L
            if comp[a] == comp[b]: continue
            ca, cb = comp[a], comp[b]
            rec(L-1, [ca if c == cb else c for c in comp], edges+[(a, b)])
    rec(m, list(range(m+1)), []); return out
def solve(x, p, w, R):
    """legs u-a-b, a,b in gap [p,p+w-1], first |x-a|, second |a-b|, lengths = R exactly. Returns list of (a,b)."""
    R = frozenset(R)
    @lru_cache(None)
    def rec(H, R):
        if not H: return ()
        h = min(H); rest = H - {h}
        for o in sorted(rest):
            d = o-h
            if d not in R: continue
            for a, b in ((h, o), (o, h)):
                d1 = abs(x-a)
                if d1 != d and d1 in R:
                    r = rec(rest-{o}, R-{d, d1})
                    if r is not None: return ((a, b),)+r
        return None
    return rec(frozenset(range(p, p+w)), R)
def stretch(E, p, w):
    s = lambda v: v if v < p else v+w
    return [(s(a), s(b)) for a, b in E]
def attempt(E, m, k, X, p):
    w = 2*k; n = m+w; S = stretch(E, p, w); D = {b-a for a, b in S}
    if len(D) < m: return None
    R = set(range(1, n+1))-D; x = X if X < p else X+w
    return solve(x, p, w, R), R, S, x
def picture(m, k, E, X, p, legs, S, x):
    w = 2*k; n = m+w
    row = ['.']*(n+1)
    for i in range(p, p+w): row[i] = '_'
    for a, b in legs: row[a] = 'a'; row[b] = 'b'
    row[x] = 'U'
    return ''.join(row)
if __name__ == "__main__":
    m, k = int(sys.argv[1]), int(sys.argv[2]); X = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    for E in gracefuls(m)[: int(sys.argv[4]) if len(sys.argv) > 4 else 10]:
        ps = []
        for p in range(1, m+1):
            r = attempt(E, m, k, X, p)
            if r and r[0] is not None: ps.append((p, r))
        C = lambda p: sorted(b-a for a, b in E if a < p <= b)
        print("edges", E, "working p:", [p for p, _ in ps])
        for p, (legs, R, S, x) in ps[:3]:
            print("   p=%d C=%s R=%s legs=%s  %s" % (p, C(p), sorted(R), [(a, b, abs(x-a), abs(a-b)) for a, b in legs], picture(m, k, E, X, p, legs, S, x)))
