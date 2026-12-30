"""The proof carried out on whole trees at the theorem's own size, recounted from scratch.
python3 whole.py diff:5 2x2 2x4 ...   (diff:k = differences mod k; 2x4 = sums in Z_2 x Z_4)"""
import sys, math, random
import numpy as np
from group import Grp, leaves, two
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
def run(kind, A, diff, r):
    k, g = A.k, A.g; L = math.log(32*k*k); n = int(k*max(5e4*L, 576*g*math.log(16*g*k*k)))+2; p = make(kind, n, k, r); n = len(p); m = n-1; P = np.array(p[1:]); V = np.arange(1, n)
    sub, add, el, dd = np.array(A.sub), np.array(A.add), np.array(A.el), np.array(A.d); deg = np.bincount(P, minlength=n); deg[1:] += 1; col = [0]*n
    for v in range(1, n): col[v] = 1-col[p[v]]
    col = np.array(col); lf = deg == 1; at = np.zeros(n, int); np.add.at(at, P, lf[1:]); at[1:] += lf[P]; c = at.max(); assert c < k and m >= k*max(5e4*L, 144*c*math.log(8*k*k))
    child = np.full(n, -1); child[P] = V
    if 9*lf.sum() >= n: d = 1; top = max((0, 1), key=lambda s: (lf & (col == s)).sum()); I = np.flatnonzero(lf & (col == top)); nb = np.where(I > 0, np.array(p)[I], 1)[:, None]
    else:
        d = 2; f = (deg == 2); f[0] = False; par = np.array(p); f &= (deg[par] == 2) & (deg[child] == 2)
        top = max((0, 1), key=lambda s: (f & (col == s)).sum()); used = bytearray(n); I = []
        for u in np.flatnonzero(f & (col == top)).tolist():
            a, b = p[u], int(child[u])
            if not (used[a] or used[b]): used[a] = used[b] = 1; I.append(u)
        I = np.array(I); nb = np.stack([par[I], child[I]], 1)
    q = len(I); assert 18*q >= n; h = np.zeros(q, int)
    if d == 2: c1 = -(-q//(4*g)); h = np.where(np.arange(q) < g*c1, np.arange(q)//c1+1, 0)
    if diff: wn = [(m-i)//k+1 for i in range(k)]; wm = [(m-i)//k+(i > 0) for i in range(k)]
    else:                                            # node counts, larger ones include 0; edge counts one less at 0
        wn = [n//k+(i < n % k) for i in range(k)]; wm = wn[:]; wm[0] -= 1
    e = np.array(A.e); sgn = np.where(col == top, 1, -1) if diff else np.ones(n, int); w = deg*sgn; isI = np.zeros(n, bool); isI[I] = True; rng = np.random.default_rng(r.randrange(2**32))
    want = [(x-d*y) for x, y in zip(el[A.wsum(enumerate(wm))], el[A.wsum(enumerate(wn))])]; neg = sub[0]
    val = lambda x, t, b: sub[x[t], x[b]] if diff else add[x[t], x[b]]
    T = np.where(col[1:] == top, V, P); B = np.where(col[1:] == top, P, V); away = ~isI[1:] & ~isI[P]
    for draws in range(1, 1500):
        x = rng.integers(k, size=n)
        if d == 2: x[nb[:, 1]] = add[x[nb[:, 0]], e[h]] if diff else sub[x[nb[:, 0]], e[h]]
        x[I] = 0
        if all((int(((w-d)*el[x, i]).sum())-want[i]) % dd[i] == 0 for i in range(g)): break
    z = x[nb[:, 0]] if diff else neg[x[nb[:, 0]]]
    N = np.array(wn)-np.bincount(x[~isI], minlength=k); M = np.array(wm)-np.bincount(val(x, T[away], B[away]), minlength=k); assert N.sum() == q and M.sum() == d*q
    flat = max(abs(N-q/k).max(), abs(M-d*q/k).max())/(math.sqrt((2.2 if d == 1 else 3)*n/k*L)+1)
    x[I] = leaves(A, N.tolist(), M.tolist(), z.tolist(), r) if d == 1 else two(A, N.tolist(), M.tolist(), z.tolist(), h.tolist(), r)
    good = (np.bincount(x, minlength=k) == wn).all() and (np.bincount(val(x, T, B), minlength=k) == wm).all()
    print('%-11s %-10s n=%d, %d free nodes with %d neighbour(s), c=%d: %s; %d draws for (C), counts off by %.2f of the allowed' % ('differences' if diff else 'sums', 'x'.join(map(str, A.d))+' '+kind[:6], n, q, d, c, 'all counts right' if good else 'WRONG', draws, flat), flush=True); return good and flat <= 1
if __name__ == '__main__':
    ok = True
    for a in sys.argv[1:]:
        A = Grp(*map(int, a.replace('diff:', '').split('x')))
        for kind in ('path', 'long legs', 'comb', 'bunches', 'random'): ok &= bool(run(kind, A, 'diff' in a, random.Random(a)))
    sys.exit(not ok)
