"""EVERY_DEPTH.md section 3 on real trees: groups in every layer, shares by a linear program, one family per layer.
Every moment of a layer is also a moment of the layer below. Rounding, order: greedy stand-ins.  sh every_depth.sh"""
import sys, random
import numpy as np
from scipy.optimize import linprog

class Tree:                                             # kids[l][i] = range of children (indices in layer l+1) of node i in layer l
    def __init__(self, N, spec, rng):
        """N hubs; spec = (lo, hi) per layer: a node draws its own mean in lo..hi, its children scatter around the mean of their parent"""
        self.kids = []; size = N; mean = [None]*N
        for l, (lo, hi) in enumerate(spec):
            k, s = [], 0
            for i in range(size):
                c = rng.randrange(lo, hi+1) if mean[i] is None else max(0, round(mean[i]*rng.uniform(.8, 1.25)))
                k.append(range(s, s+c)); s += c
            nxt = [None]*s
            if l+1 < len(spec):
                a, b = spec[l+1]
                for i in range(size):
                    m = rng.uniform(a, b)               # so loads of neighbours in the tree go together: uneven parents
                    for c in k[i]: nxt[c] = m
            self.kids.append(k); size = s; mean = nxt
        self.sizes = [N]+[k[-1].stop for k in self.kids]; self.D = len(spec); self.n = 1+sum(self.sizes)
        self.V = [None]*(self.D+1); self.V[self.D] = np.ones((size, 1))         # entries: number of descendants in each layer
        for l in range(self.D-1, -1, -1):
            c = np.vstack([np.zeros((1, self.V[l+1].shape[1])), np.cumsum(self.V[l+1], 0)]); k = self.kids[l]
            self.V[l] = np.hstack([np.ones((len(k), 1)), np.array([c[r.stop]-c[r.start] for r in k])])

def white(V):
    C = V.T@V/len(V); w, Q = np.linalg.eigh(C/np.sqrt(np.outer(np.diag(C), np.diag(C)))); ok = w > 1e-9
    return V/np.sqrt(np.diag(C))@Q[:, ok]/np.sqrt(w[ok])

def even(idx, U, rng):                                  # an order with small partial sums: halve again and again, pairs split by sign
    idx = list(idx)
    if len(idx) < 3 or np.ptp(U[idx], 0).max() < 1e-9: return idx
    z = 0; a, b = [], []; p = U[idx]@np.array([rng.gauss(0, 1) for _ in range(U.shape[1])]); idx = [idx[i] for i in np.argsort(p)]
    if len(idx) % 2: (a if rng.random() < .5 else b).append(idx.pop(rng.randrange(len(idx))))
    for i in range(0, len(idx), 2):
        d = U[idx[i]]-U[idx[i+1]]; s = float(z@d if i else 0) <= 0; z = z+(d if s else -d); a.append(idx[i+(not s)]); b.append(idx[i+s])
    return even(a, U, rng)+even(b, U, rng)

def lane(T, l, cells, M, rng, info, half=False):
    """cells = list of (low nodes in order, high nodes in order) per stretch of the parents. Returns per stretch its length and planned items."""
    if l == T.D:
        return [(len(a)+len(b), [((r+.5)/len(L), l, v, s) for s, L in ((1, a), (-1, b)) for r, v in enumerate(L)], []) for a, b in cells]
    V, ival, own = T.V[l], [], []                       # ival[j] = {end: nodes drafted in interval j}
    for b, (lo, hi) in enumerate(cells):
        e = max(1, round((len(lo)+len(hi))/2/M[l]))
        for q in range(e): ival.append({1: lo[len(lo)*q//e:len(lo)*(q+1)//e], -1: hi[len(hi)*q//e:len(hi)*(q+1)//e]}); own.append((b, q, e))
    J = len(ival); assert J >= 3; side = lambda j: 1 if j % 2 == 0 else -1; scale = V.max(0).clip(1); theta = {}; groups = []; x = None
    for j in range(J):
        G = list(ival[j][side(j)]) if j == 0 else list(ival[j-1][side(j)])+list(ival[j][side(j)])
        if j == 0: x = V[G].sum(0); th = np.ones(len(G))
        else:
            r = (V[G].sum(0)-x)/scale; nn = len(G); W = V[G]/scale           # sum (1-theta) V = x of the stretch before
            if half: th = np.full(nn, .5); x = V[G].sum(0)/2                     # control: no balancing
            else:
                A = np.vstack([np.hstack([np.eye(nn), -np.ones((nn, 1))]), np.hstack([-np.eye(nn), -np.ones((nn, 1))])])
                lp = linprog([0]*nn+[1], A_eq=np.hstack([W.T, np.zeros((W.shape[1], 1))]), b_eq=r-.5*W.sum(0), A_ub=A, b_ub=np.zeros(2*nn), bounds=[(-.5, .5)]*nn+[(0, .5)], method="highs")
                if lp.status: raise ValueError(f"no shares in layer {l+1}, group of {nn}")
                th = .5+lp.x[:nn]; info['shift'][l] = max(info['shift'][l], lp.x[-1]); assert np.abs(W.T@th-r).max() < 1e-6; x = (W.T@th)*scale
        theta.update(zip(G, th)); groups.append(G)
    extra = list(ival[J-1][-side(J-1)])                                      # the other end's last nodes: lone, from the last moment
    U = white(T.V[l+1]); sub = [{1: [], -1: []} for _ in range(J)]; cur = {1: 0, -1: 0}; par = T.kids[l]
    for j, G in enumerate(groups):                                           # each child: forward or backward, sums close to the shares
        ch = [(c, theta[i]) for i in G for c in par[i]]; rng.shuffle(ch); s = -side(j); z = 0
        for c, t in ch:
            f = np.abs(z+(1-t)*U[c]).max() <= np.abs(z-t*U[c]).max() if 1e-9 < t < 1-1e-9 else t > .5
            z = z+((1-t) if f else -t)*U[c]
            sub[j if f else j-1][s].append(c)
    lone = sub[J-1][1]+sub[J-1][-1]+[c for i in extra for c in par[i]]; rng.shuffle(lone); sub[J-1] = {1: [], -1: []}; z = 0
    for c in lone:                                                           # lone stretch: half to each end
        s = 1 if np.abs(z+U[c]).max() <= np.abs(z-U[c]).max() else -1; z = z+s*U[c]; sub[J-1][s].append(c)
    below = lane(T, l+1, [(even(q[1], U, rng), even(q[-1], U, rng)) for q in sub], M, rng, info, half)
    res = [[0., [], []] for _ in cells]; hub = [0.]*J
    for j, G in enumerate(groups):
        for i in G: hub[j] += theta[i]; hub[j-1 if j else 0] += 1-theta[i]
    hub[J-1] += len(extra)
    for j in range(J): res[own[j][0]][2].append((hub[j]+below[j][0], j))
    for R in res:
        tot = sum(a for a, _ in R[2]); R[0] = tot; at = 0
        for ln, j in R[2]:
            f0, f1 = at/tot, (at+ln)/tot; at += ln
            R[1] += [(f0, l, i, side(j)) for i in groups[j]]+([(f0, l, i, -side(j)) for i in extra] if j == J-1 else [])
            R[1] += [(f0+(f1-f0)*t, a, v, s) for t, a, v, s in below[j][1]]
    return res

def run(T, M, seed, half=False):
    rng = random.Random(seed); info = {'shift': [0.]*T.D}; U = white(T.V[0]); o = even(range(T.sizes[0]), U, rng); lo, hi, z = [], [], 0
    for i in o:
        s = 1 if np.abs(z+U[i]).max() <= np.abs(z-U[i]).max() else -1; z = z+s*U[i]; (lo if s > 0 else hi).append(i)
    (ln, items, _), = lane(T, 0, [(lo, hi)], M, rng, info, half); n = T.n; assert len(items) == n-1 and abs(ln-(n-1)) < 1e-3
    items.sort(key=lambda a: (a[0], a[1])); lab = [np.zeros(s, int) for s in T.sizes]; p, q = 1, n-1
    for _, l, v, s in items:
        if s > 0: lab[l][v] = p; p += 1
        else: lab[l][v] = q; q -= 1
    assert p == q+1 and len(np.unique(np.concatenate(lab))) == n-1
    cnt = np.bincount(lab[0], minlength=n)
    for l in range(T.D):
        up = np.repeat(lab[l], [len(r) for r in T.kids[l]]); cnt = cnt+np.bincount(np.abs(up-lab[l+1]), minlength=n)
    assert cnt[0] == 0 and cnt.sum() == n-1
    run.lab = lab, items
    return int(np.abs(np.cumsum(cnt)-np.arange(n)).max()), info['shift']

if __name__ == "__main__":
    for a in sys.argv[1:]:
        N, spec, M, seed = a.split(';'); spec = [tuple(map(int, s.split('-'))) for s in spec.split(',')]; M = list(map(int, M.split(',')))
        T = Tree(int(N), spec, random.Random(int(seed)))
        try: e, sh = run(T, M, int(seed))
        except ValueError as x: print(f"layers below the root {T.D+1}, hubs {N:>4}, n={T.n:7d}  groups per end {M}: GROUPS TOO SMALL, {x}"); continue
        half = run(T, M, int(seed), True)[0]; inner = 1+sum(T.sizes[:-1])
        print(f"layers below the root {T.D+1}, hubs {N:>4}, children {','.join('%d-%d' % s for s in spec):20s} n={T.n:7d}  groups per end {','.join(map(str, M)):9s} error {e:4d}  (all shares 1/2: {half:4d})   n^(1/3) {T.n**(1/3):.0f}  sqrt(non-leaves) at most {inner**.5:.0f}  sqrt n {T.n**.5:.0f}   largest share shifts {' '.join('%.2f' % s for s in sh)}", flush=True)
