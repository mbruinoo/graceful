"""Section 11: E[|U - mean|^2 given (C)] <= |R| + N + 4k, by listing all labellings of R (sums and differences). Also section 4: P(C) >= 1/k."""
import sys, itertools, random, math
import numpy as np
from groups import G, tree, adj, colour, free
r = random.Random(4); ok = True; top = 0; over = 0; N = 0; dmin = 9
for t in range(700):
    g = G(*[(2,), (3,), (4,), (2, 2), (6,)][t % 5]); k = g.k; nR = {2: 9, 3: 7, 4: 6, 6: 5}[k]; signed = t % 3 != 0 and len(g.mod) == 1
    p = tree(r.randrange(nR-2, nR+7), r, r.randrange(3)); a = adj(p); n = len(a); m = n-1; c = colour(a); d = r.choice((1, 2))
    # any set of nodes of one colour and degree d serves here
    I = [v for v in range(n) if c[v] == 0 and len(a[v]) == d]
    if not I or not 1 <= n-len(I) <= nR: continue
    R = [v for v in range(n) if v not in I]; pos = {v: i for i, v in enumerate(R)}
    w = [len(a[v])*(1 if c[v] == 0 or not signed else -1)-d for v in R]
    E = [(u, v) if c[u] == 0 else (v, u) for v, u in enumerate(p) if u is not None and v in pos and u in pos]
    X = np.array(list(itertools.product(range(k), repeat=len(R)))); tab = g.sub() if signed else g.add
    el = np.array(g.el); s = (np.array(w)[None, :, None]*el[X]).sum(1) % np.array(g.mod)
    dev = np.zeros(len(X)); one = np.eye(k)
    dev += ((one[X].sum(1)-len(R)/k)**2).sum(1)
    if E: L = np.stack([tab[X[:, pos[u]], X[:, pos[v]]] for u, v in E], 1); dev += ((one[L].sum(1)-len(E)/k)**2).sum(1)
    for tgt in {tuple(x) for x in s}:                 # every right side that can occur
        i = (s == tgt).all(1); ok &= i.mean() >= 1/k-1e-12; e = dev[i].mean(); b = len(R)+len(E)
        N += 1; top = max(top, e/(b+4*k)); over += e > b*(1-1/k)+1e-9; dmin = min(dmin, i.mean()*k)
print('%d conditional averages: at most %.3f of |R| + N + 4k; k P(C) at least %.2f' % (N, top, dmin)); ok &= top <= 1 and N > 300
print('control: without the extra 4k (the unconditional value) it fails in', over, 'cases'); ok &= over > 0
sys.exit(not ok)
