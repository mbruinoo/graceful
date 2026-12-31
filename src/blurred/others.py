# Is the error of the pieces numbering just "minus the number of other edges of length <= t"?  For each tree: largest |e(t)|,
# and largest |e(t) + others(t)| over t <= n - sigma, where others = edges that are neither inside a piece nor the chosen edge of a piece.
import math, random
from every import tree, number
rng = random.Random(1)
for n in (10000, 1000000):
    h = math.ceil(math.sqrt(n)/3)
    for sh in "path binary attach uniform preferential hubpath".split():
        par = tree(n, sh, rng)
        # cut set, as in every.number
        size = [1]*n; S = [False]*n
        for u in range(n-1, -1, -1):
            if size[u] > h: S[u] = True; size[u] = 0
            if u: size[par[u]] += size[u]
        x, sigma, D, k = number(par, h)
        chosen = set(); inpiece = set()
        for v in range(1, n):        # a piece's chosen edge: the edge from its top node to its parent (a cut node);
            u = par[v]               # the piece holding node 0 (if any) takes one edge down to a cut node
            if not S[u] and not S[v]: inpiece.add(v)
            elif S[u] and not S[v]: chosen.add(v)
        if not S[0]:
            chosen.add(next(v for v in range(1, n) if S[v] and not S[par[v]] ))
        al = [0]*(n+1); ot = [0]*(n+1)
        for v in range(1, n):
            L = abs(x[v]-x[par[v]]); al[L] += 1
            if v not in inpiece and v not in chosen: ot[L] += 1
        longer = others = 0; E = F = 0; tot = sum(ot)
        for t in range(n-2, -1, -1):
            longer += al[t+1]; others += ot[t+1]
            e = longer - (n-1-t); E = max(E, abs(e))
            if t <= n - sigma: F = max(F, abs(e + (tot - others)))      # reader B counts for t <= M = n - sigma
        print(f"n={n:7d} {sh:12s} h={h:3d} others={tot:5d}  largest |e| = {E:5d}   largest |e + others of length <= t|, t <= n - sigma = {F:4d}")
