"""Theorem B exactly as proved: R = 28Dw, C >= 56 D^2 w, the start of section 5 and the moves of section 4, with the
choices the proof makes.  Everything is recounted from the definition at the end.
usage: python3 thm_b.py            (the runs of the write-up)"""
import sys, random, math
from common import *

def induced_matching(par, M):
    """(2D-1) nodes per edge: strip from the deepest level.  Returns edges (y, z) of the tree on 0..M-1, pairwise not joined."""
    kids = [[] for _ in range(M)]; dep = [0] * M
    for i in range(1, M): kids[par[i]].append(i); dep[i] = dep[par[i]] + 1
    alive = [True] * M; out = []
    def strip(g):
        st = [g]
        while st:
            u = st.pop(); alive[u] = False; st.extend(v for v in kids[u] if alive[v])
    for z in sorted(range(M), key=lambda i: -dep[i]):
        if not alive[z] or z == 0: continue
        y = par[z]
        if y == 0:                                   # only a star is left
            out.append((y, z)); strip(0); break
        g = par[y]
        for y2 in kids[g]:
            if alive[y2]:
                live = [v for v in kids[y2] if alive[v]]
                if live: out.append((y2, live[0]))
        strip(g)
    return out

def exact(par, C=None, tail=None, controls=None):
    n = len(par); D = max(degrees(par)); c = cuts(par); w = max(2, max(c[1:]))
    R = 28 * D * w; b = D * R + w; S = b + 4 * D * w; M = (2 * D - 1) * R + 1
    Cmin = 56 * D * D * w
    if C is None: C = Cmin
    assert C >= Cmin and C >= R + S and C + 1 >= M + R
    if n - 1 < 2 * C: return None
    col, P, Q, x = numbering(par); at = [0] * n
    deg = degrees(par); last = list(range(n)); kids = [[] for _ in range(n)]
    for i in range(1, n): last[par[i]] = i; kids[par[i]].append(i)
    nb = adjacency(par)
    stat = dict(leafdrops=0, twodrops=0, units=0, matched=0)
    # section 5: the boundary near the long end
    K0 = (n - 1) % C
    if 1 <= K0 <= R:
        E = induced_matching(par, M); assert len(E) >= K0, (len(E), K0)
        want = {}
        for j, (y, z) in enumerate(E[:K0]):
            lo, hi = (y, z) if col[y] == 0 else (z, y)
            want[lo] = j; want[hi] = n - 1 - (K0 - 1 - j)
        old = {x[i]: i for i in range(M)}
        free = {x[i] for i in range(M)} - set(want.values())
        for i in range(M):
            if i not in want and x[i] in free: free.discard(x[i]); want[i] = x[i]
        rest = [[], []]
        for v in sorted(free): rest[0 if v < n // 2 and v < P[M] else 1].append(v)
        for i in range(M):
            if i not in want: want[i] = rest[col[i]].pop()
        for i, v in want.items(): x[i] = v
        stat["matched"] = K0
    N = longer(par, x); errs = []
    for t in range(C, n - 1, C):
        K = n - 1 - t; e = N[t] - K
        if K0 and K == K0 <= R: assert e == 0; continue
        assert 0 <= e <= c[K] - 1; errs.append(e)
        if e == 0: continue
        assert K - R >= 1 and K + S <= n
        A = range(K - R, K); new = {}
        def partners(colour, m):
            out = [u for u in range(K + b, K + S) if col[u] == colour and par[u] >= K + b and last[u] < K + S]
            assert len(out) >= w >= m; return out[:m]
        inner = [[v for v in A if deg[v] == 1 and par[v] >= K - R and col[v] == h] for h in (0, 1)]
        case1 = [h for h in (0, 1) if len(inner[h]) >= w - 1]
        if case1:
            h = case1[0]
            for v, u in zip(inner[h][:e], partners(h, e)): new[v] = x[u]; new[u] = x[v]
            stat["leafdrops"] += e
        else:
            plain = {v for v in A if deg[v] == 2 and par[v] >= K - R and last[v] < K}
            assert R - len(plain) <= 7 * w - 8
            place = {x[v]: v for v in A}
            m1 = 14 * D * w - 12 * w; h = None; ww = None
            if e % 2:
                for u in range(K, K + m1):
                    if par[u] >= K and last[u] < K + S:
                        z = par[u]; h = col[u]
                        if h == 1: y = n - 1 - (Q[K] - 1 - (P[z] - P[K]))
                        else: y = P[K] - 1 - (Q[z] - Q[K])
                        ww = place[y]                       # the proof says it is in A
                        assert col[ww] == h
                        if ww in plain: break
                else: raise AssertionError("no unit")
                r = partners(h, 1 + e // 2)
                new[u] = x[ww]; new[ww] = x[r[0]]; new[r[0]] = x[u]; r = r[1:]; stat["units"] += 1
            else: h = 0; r = partners(0, e // 2)
            V = [v for v in A if v in plain and v != ww and col[v] == h][:e // 2]; assert len(V) == e // 2
            for v, u in zip(V, r): new[v] = x[u]; new[u] = x[v]
            stat["twodrops"] += e // 2
        d = 0
        for u, y in new.items():
            for v in nb[u]:
                assert v not in new and K - R <= v < K + S
                d += (abs(y - x[v]) > t) - (abs(x[u] - x[v]) > t)
        assert d == -e, (t, e, d)
        for u, y in new.items(): x[u] = y
    assert sorted(x) == list(range(n))
    N = longer(par, x)
    for t in range(C, n - 1, C): assert N[t] == n - 1 - t, t
    return dict(n=n, D=D, w=w, C=C, last=K0, blocks=len(errs) + 1, wrong_before=sum(e > 0 for e in errs), max_err=max(errs, default=0), **stat)

def shape(name, n, rng):
    nb = [[] for _ in range(n)]
    def join(i, p): nb[i].append(p); nb[p].append(i)
    if name.startswith("random"):
        D = int(name[6:]); op = [0]
        for i in range(1, n):
            k = rng.randrange(len(op)); u = op[k]; join(i, u)
            if len(nb[u]) == D: op[k] = op[-1]; op.pop()
            op.append(i)
    elif name == "binary":
        for i in range(1, n): join(i, (i - 1) // 2)
    elif name.startswith("paths"):                      # long bare paths joined as a binary tree
        L = int(name[5:])
        for i in range(1, n):
            q, k = divmod(i, L); join(i, i - 1 if k else ((q - 1) // 2) * L + L - 1)
    elif name.startswith("subdiv"):                     # random tree of degree 3, each edge a path of L edges
        L = int(name[6:]); m = (n - 1) // L + 1; op = [0]; cnt = [0] * m; new = m
        for i in range(1, m):
            k = rng.randrange(len(op)); u = op[k]; cnt[u] += 1; cnt[i] = 1
            if cnt[u] == 3: op[k] = op[-1]; op.pop()
            op.append(i); prev = u
            for _ in range(L - 1): join(new, prev); prev = new; new += 1
            join(i, prev)
        nb = nb[:new]
    return nb

def spider_together(n, legs):
    """a spider whose legs are grown in turn: an order that is not depth-first, w = legs, all nodes but one of degree 2."""
    return [-1] + [0 if i <= legs else i - legs for i in range(1, n)]
def blocks_of_legs(n, legs, run):
    """the same spider, each leg grown by a random run at a time."""
    rng = random.Random(9); end = [0] * legs; par = [-1]; j = 0
    while len(par) < n:
        for _ in range(rng.randint(1, run)):
            if len(par) < n: par.append(end[j]); end[j] = len(par) - 1
        j = rng.randrange(legs)
    return par

if __name__ == "__main__":
    rng = random.Random(5); tot = 0
    def go(name, par, C=None):
        global tot
        s = exact(par, C)
        print(name, "too small" if s is None else s, flush=True); tot += s is not None
    for name, n in (("random3", 200000), ("random4", 300000), ("random5", 400000), ("binary", 200000), ("paths3000", 200000),
                    ("paths501", 200000), ("subdiv40", 200000), ("subdiv7", 200000)):
        nb = shape(name, n, rng); r = next(u for u in range(len(nb)) if len(nb[u]) == 1); par = depth_first(nb, r)
        go(name, par)
        n = len(par); D = max(degrees(par)); w = max(2, max(cuts(par)[1:])); C = 56 * D * D * w
        # choose C so that the last block has 1, 2, about R/2 and R lengths
        for K0 in (1, 2, 14 * D * w, 28 * D * w):
            q = (n - 1 - K0) // C
            if q >= 1: cut = K0 + q * C + 1; go(f"{name} last block {K0}", par[:cut]) if max(cuts(par[:cut])[1:]) == w and max(degrees(par[:cut])) == D else None
    for legs in (3, 4, 5): go(f"spider {legs} legs together", spider_together(150000, legs))
    for legs in (3, 4, 5):
        for run in (3, 50, 2000): go(f"spider {legs} legs, runs to {run}", blocks_of_legs(150000, legs, run))
    print("trees done by the construction, all exact:", tot)
