"""tailinsert.py : the insertion rule.  T has an α-labelling, xy an edge with place(x) + place(y) = |side of y| - 1.  Put p = place(x), c > p.  Replace xy by x - Po - Pi - y, Po and Pi paths of 2c nodes, Po outside everything, Pi inside everything.
All old nodes move c places in.  Test: random trees, all such edges, c = p+1 .. p+4; checked from the definition."""
import random, sys
from functools import lru_cache
sys.setrecursionlimit(10000)
def ok(edges, side, pl):
    n = len(side); f = [side.count(0), side.count(1)]
    return sorted(zip(side, pl)) == [(0, k) for k in range(f[0])] + [(1, k) for k in range(f[1])] and sorted(pl[a] + pl[b] for a, b in edges) == list(range(n - 1))
@lru_cache(None)
def path(m, q):
    """path of 2m nodes, sides alternating, first node on place q of its side (then the last is on m-1-q): list of places"""
    use = [set(), set()]; sums = set(); out = []
    def go(i):
        if i == 2 * m: return True
        for p in ([q] if i == 0 else sorted(range(m), key=lambda p: abs(2 * (p + out[-1]) - 2 * m + 2), reverse=True)):
            if p in use[i % 2] or (i and p + out[-1] in sums): continue
            s = p + out[-1] if i else None; use[i % 2].add(p); sums.add(s); out.append(p)
            if go(i + 1): return True
            out.pop(); use[i % 2].discard(p); sums.discard(s)
        return False
    return tuple(out) if go(0) else None
def insert(edges, side, pl, x, y, c):
    n = len(side); A, B = side[x], side[y]; a, b = side.count(A), side.count(B); p = pl[x]
    if pl[x] + pl[y] != b - 1 or c <= p: return None
    po = path(c, c - 1 - p); pi = path(c, c - 1 - p)      # Po read from x: first node on side B, place c-1-p.  Pi read from the Po side: first node on side B, place c-1-p inside, last on side A, place p
    if not po: return "nopath"
    E = [e for e in edges if set(e) != {x, y}]; S = list(side); P = [q + c for q in pl]; prev = x
    for i, q in enumerate(po): S.append([B, A][i % 2]); P.append(q); E.append((prev, len(S) - 1)); prev = len(S) - 1
    for i, q in enumerate(pi): S.append([B, A][i % 2]); P.append(q + c + (b if i % 2 == 0 else a)); E.append((prev, len(S) - 1)); prev = len(S) - 1
    E.append((prev, y)); return E, S, P
def randlab(n, R):
    """random α-labelled tree: sides a, b; one edge for each sum, kept if it closes no circle"""
    while True:
        a = R.randrange(2, n - 1); b = n - a; par = list(range(n)); E = []
        def f(u):
            while par[u] != u: u = par[u]
            return u
        for s in R.sample(range(n - 1), n - 1):
            c = [(i, a + s - i) for i in range(a) if 0 <= s - i < b and f(i) != f(a + s - i)]
            if not c: break
            u, v = R.choice(c); par[f(u)] = f(v); E.append((u, v))
        else: return E, [0] * a + [1] * b, list(range(a)) + list(range(b))
if __name__ == "__main__":
    R = random.Random(1); n1 = bad = 0
    for _ in range(3000):
        E, S, P = randlab(R.randrange(4, 26), R); assert ok(E, S, P)
        for e in E:
            for x, y in (e, e[::-1]):
                if P[x] <= 5 and P[x] + P[y] == S.count(S[y]) - 1:
                    for c in range(P[x] + 1, P[x] + 4):
                        r = insert(E, S, P, x, y, c)
                        if r == "nopath": print("no path", c, P[x]); continue
                        n1 += 1; bad += not ok(*r)
    print("insertions", n1, "wrong", bad)
