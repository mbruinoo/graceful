"""The proof carried out on whole trees at the theorem's own size, recounted from scratch.  python3 whole.py k [k ...]"""
import sys, math, random, time
import numpy as np
from steps import leaves, two
def make(kind, n, k, r):
    """parent array of a tree on about n nodes, at most k - 1 leaves at a node"""
    p = [-1]
    if kind == 'path': p += list(range(n-1))
    elif kind == 'long legs':                       # a random tree with every edge replaced by a path of 24 edges
        ends = [0]
        while len(p) < n:
            v = r.choice(ends)
            for _ in range(24): p.append(v); v = len(p)-1
            ends.append(v)
    elif kind == 'comb':                             # a path, k - 1 leaves at every node
        v = 0
        while len(p) < n: p += [v]*(k-1); p.append(v); v = len(p)-1
        p += [v, len(p)]
    elif kind == 'bunches':                          # k - 1 leaves together, far apart: just over n/9 leaves
        v = 0
        while len(p) < n:
            for _ in range(8*(k-1)-1): p.append(v); v = len(p)-1
            p += [v]*(k-1)
    elif kind == 'random':
        cnt = [0]                                    # random attachment; then no node keeps k leaves
        for v in range(1, n): u = r.randrange(v); p.append(u)
        for _ in range(9):
            ch = np.bincount(np.array(p[1:]), minlength=len(p)); seen = {}
            for v in range(1, len(p)):
                if ch[v] == 0:
                    seen[p[v]] = seen.get(p[v], 0)+1
                    if seen[p[v]] >= k-(p[v] == 0): p.append(v)
            if max(seen.values()) < k: break
    return p
def run(kind, k, r):
    n = int(5e4*k*math.log(32*k*k))+2; p = make(kind, n, k, r); n = len(p); m = n-1; P = np.array(p[1:]); V = np.arange(1, n)
    deg = np.bincount(P, minlength=n); deg[1:] += 1; col = [0]*n
    for v in range(1, n): col[v] = 1-col[p[v]]
    col = np.array(col); lf = deg == 1; at = np.zeros(n, int); np.add.at(at, P, lf[1:]); at[1:] += lf[P]; c = at.max(); assert c < k and m >= max(5e4*k*math.log(32*k*k), 144*c*k*math.log(8*k*k))
    child = np.full(n, -1); child[P] = V             # the child of a node of degree 2 (not the root)
    if 9*lf.sum() >= n: d = 1; top = max((0, 1), key=lambda s: (lf & (col == s)).sum()); I = np.flatnonzero(lf & (col == top)); nb = np.where(I > 0, np.array(p)[I], 1)[:, None]
    else:
        d = 2; g = (deg == 2); g[0] = False; par = np.array(p); g &= (deg[par] == 2) & (deg[child] == 2)
        top = max((0, 1), key=lambda s: (g & (col == s)).sum()); used = bytearray(n); I = []
        for u in np.flatnonzero(g & (col == top)).tolist():
            a, b = p[u], int(child[u])
            if not (used[a] or used[b]): used[a] = used[b] = 1; I.append(u)
        I = np.array(I); nb = np.stack([par[I], child[I]], 1)
    q = len(I); assert 18*q >= n; h = np.zeros(q, int); h[:-(-q//4) if d == 2 else 0] = 1; w = deg*np.where(col == top, 1, -1); isI = np.zeros(n, bool); isI[I] = True; S = m*n//2; rng = np.random.default_rng(r.randrange(2**32))
    for draws in range(1, 400):
        x = rng.integers(k, size=n)
        if d == 2: x[nb[:, 1]] = (x[nb[:, 0]]+h) % k
        x[I] = 0
        if (int(((w-d)*x).sum())+(d-1)*S) % k == 0: break
    want = lambda lo: np.array([(m-i)//k+(1 if i >= lo else 0) for i in range(k)])  # how many of lo..m are = i mod k
    f = ~isI[1:] & ~isI[P]; ln = (x[1:]-x[P])*np.where(col[1:] == top, 1, -1) % k
    N = want(0)-np.bincount(x[~isI], minlength=k); M = want(1)-np.bincount(ln[f], minlength=k); assert N.sum() == q and M.sum() == d*q
    W = n/k; L = math.log(32*k*k); D = math.sqrt((2.2 if d == 1 else 3)*W*L); flat = max(abs(N-q/k).max(), abs(M-d*q/k).max())/(D+1); z = x[nb[:, 0]].tolist()
    y, K, sw = leaves(k, N.tolist(), M.tolist(), z, r) if d == 1 else two(k, N.tolist(), M.tolist(), z, h.tolist(), r)
    x[I] = y; ln = (x[1:]-x[P])*np.where(col[1:] == top, 1, -1) % k; good = (np.bincount(x, minlength=k) == want(0)).all() and (np.bincount(ln, minlength=k) == want(1)).all()
    print('k=%d %-10s n=%d, %d free nodes with %d neighbour(s), c=%d: %s; %d draws for (C), counts off by %.2f of the allowed, %d swaps' % (k, kind, n, q, d, c, 'k-gracious, recounted' if good else 'WRONG', draws, flat, sw), flush=True); return good and flat <= 1
if __name__ == '__main__':
    ok = True
    for k in map(int, sys.argv[1:]):
        for kind in ('path', 'long legs', 'comb', 'bunches', 'random'): ok &= bool(run(kind, k, random.Random(k)))
    sys.exit(not ok)
