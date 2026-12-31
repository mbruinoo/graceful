"""DEPTH_LOG.md section 4 on real trees: families of parents of different density feed the same family of children.
Families are treated in order of size; each keeps all moments of the earlier ones; the clock is refined after each.  sh merged.sh"""
import sys, random
import numpy as np
from scipy.optimize import linprog
from every_depth import even, white as white0

def white(V): return white0(V[:, V.max(0) > 0])          # drop entries that are 0 on the whole family

def tree(spec, rng):
    """spec: list of families (name, parent specs); parent spec = (parent family or 'U', count or (lo, hi) children per parent, mean load factor range)"""
    fam, par, load = {}, {}, {}
    for name, src in spec:
        fam[name] = []
        for p, k in src:
            if p == 'U': new = [('U', None)]*k
            else:
                lo, hi = k; new = []
                for v in fam[p]:
                    m = load[v]*(hi-lo)+lo; new += [(p, v)]*max(0, round(m*rng.uniform(.7, 1.3)))
            bias = rng.random()*.4
            for i, (q, v) in enumerate(new):
                node = (name, len(fam[name])); fam[name].append(node); par[node] = v
                load[node] = min(1, max(0, (rng.random()*.6+bias)))        # each source has its own mean load
    return fam, par

def split(w, U):
    """choose y[i] in {0,1} with sum (y-w) U small: greedy, then single changes and exchanges while they help"""
    y = np.zeros(len(w)); z = np.zeros(U.shape[1])
    for i in range(len(w)):
        a = z+(1-w[i])*U[i]; b = z-w[i]*U[i]; y[i] = w[i] > 1-1e-9 or (w[i] > 1e-9 and a@a <= b@b); z = a if y[i] else b
    free = np.where((w > 1e-9) & (w < 1-1e-9))[0]
    for _ in range(30):
        if len(free) < 2: break
        d = (1-2*y[free])[:, None]*U[free]; one = ((z+d)**2).sum(1); i = int(one.argmin()); best = z@z
        k = min(len(free), 150); e = d[:k]; g = (z@z)+2*(e@z)[:, None]+2*(e@z)[None]+(e*e).sum(1)[:, None]+(e*e).sum(1)[None]+2*e@e.T; np.fill_diagonal(g, 1e18); p, q = divmod(int(g.argmin()), k)
        if min(one[i], g[p, q]) >= best-1e-9: break
        for m in ([i] if one[i] <= g[p, q] else [p, q]): z = z+d[m]; y[free[m]] = 1-y[free[m]]
    return y > .5

def run(fam, par, M, seed, half=False, grow=1.):
    rng = random.Random(seed); names = list(fam); kids = {}; n1 = sum(map(len, fam.values()))
    for v, p in par.items(): kids.setdefault(p, []).append(v)
    bearing = [f for f in names if any(v in kids for v in fam[f])]
    ix = {f: i for i, f in enumerate(names)}; D = {}; W = {}; chd = {f: [] for f in names}
    for v, p in par.items():
        if p and v[0] not in chd[p[0]]: chd[p[0]].append(v[0])
    for f in reversed(names):                                              # W: itself; for each family of children the sum of their W (so every route down has its own entry)
        dim = {c: len(W[fam[c][0]]) for c in chd[f]}
        for v in fam[f]:
            part = {c: np.zeros(dim[c]) for c in chd[f]}
            for c in kids.get(v, []): part[c[0]] += W[c]
            W[v] = np.concatenate([[1.]]+[part[c] for c in chd[f]]); D[v] = W[v]
    parents = {f: {par[v][0] for v in fam[f] if par[v]} for f in names}; kap = {}
    for f in names: kap[f] = max([len(fam[f])]+[kap[p] for p in parents[f]])
    ht = {}
    for f in reversed(names): ht[f] = max([0]+[1+ht[c] for c in names if f in parents[c]])
    for f in names: kap[f] /= grow**(ht[f]-1)                              # groups larger by a factor grow for each layer further up
    order = sorted(bearing, key=lambda f: (kap[f], ix[f]))
    lev = [dict(at=np.array([0]), own=np.array([float(len(kids[None]))]), below={})]          # level 0: children of U over all time
    supply = {f: [] for f in names}
    for f in names:
        top = [v for v in fam[f] if par[v] is None]
        if not top: continue
        U = white(np.array([D[v] for v in fam[f]])); num = {v: i for i, v in enumerate(fam[f])}; z = 0; E = {1: [], -1: []}
        for i in even([num[v] for v in top], U, rng): s = 1 if np.abs(z+U[i]).max() <= np.abs(z-U[i]).max() else -1; z = z+s*U[i]; E[s].append(fam[f][i])
        supply[f] += [(0, 0, s, E[s]) for s in E]; lev[0]['below'][f] = np.array([sum(D[v].sum()-1 for v in top)])
    def clock():
        """time of every moment: inside each interval of a level the next level's intervals are as long as what closes in them"""
        fine = len(lev[-1]['at']); close = np.zeros(fine); C = [None]*len(lev)
        for j in range(len(lev)-1, -1, -1):
            L = lev[j]; w = L['own']+sum(L['below'].values()); seg = np.append(L['at'], fine)
            C[j] = w+(np.add.reduceat(C[j+1], np.searchsorted(lev[j+1]['at'], L['at'])) if j+1 < len(lev) else 0)
        ends = np.array([0., n1]); at = lev[0]['at']; T = [ends]
        for j in range(1, len(lev)):
            a, up = lev[j]['at'], np.searchsorted(lev[j]['at'], lev[j-1]['at']); t = np.zeros(len(a)+1); prev = T[-1]; bd = np.append(up, len(a))
            for i in range(len(up)):
                c = C[j][bd[i]:bd[i+1]]; c = c if c.sum() > 0 else np.ones(len(c)); t[bd[i]:bd[i+1]] = prev[i]+(prev[i+1]-prev[i])*np.append(0, np.cumsum(c)[:-1])/c.sum()
            t[-1] = n1; T.append(t)
        return T
    placed = []; moved = 0; worst = 0; track = []
    for f in order:
        T = clock(); fine = T[-1]; V = np.array([D[v] for v in fam[f]]); num = {v: i for i, v in enumerate(fam[f])}
        V = V[:, V.max(0) > 0]; tau = 2*M*n1/kap[f]
        nodes = [(T[l][q]+(T[l][q+1]-T[l][q])*(r+.5)/len(L), s, num[v]) for l, q, s, L in supply[f] for r, v in enumerate(L)]
        cut, start = [], []                                               # new moments: all old ones, gaps cut evenly
        for i in range(len(fine)-1):
            e = max(1, int((fine[i+1]-fine[i])/tau)); start.append(len(cut)); cut += [fine[i]+(fine[i+1]-fine[i])*k/e for k in range(e)]
        for L in lev: L['at'] = np.array(start)[L['at']]
        J = len(cut); cut = np.array(cut); I = {1: [[] for _ in range(J)], -1: [[] for _ in range(J)]}
        for t, s, i in sorted(nodes): I[s][np.searchsorted(cut, t, 'right')-1].append(i)
        side = lambda j: 1 if j % 2 == 0 else -1; scale = V.max(0); x = None; th = {}; G = []
        for j in range(J):
            g = I[side(j)][j-1]*(j > 0)+I[side(j)][j]; g = g if j else I[1][0]; G.append(g); W = V[g]/scale; nn = len(g)
            if j == 0: t = np.ones(nn)
            elif half: t = np.full(nn, .5)
            else:
                r = W.sum(0)-x/scale; A = np.vstack([np.hstack([np.eye(nn), -np.ones((nn, 1))]), np.hstack([-np.eye(nn), -np.ones((nn, 1))])]); b0 = float(np.clip(r[int(np.argmax(W.sum(0)))]/W.sum(0).max(), .1, .9))
                lp = linprog([0]*nn+[1], A_eq=np.hstack([W.T, np.zeros((W.shape[1], 1))]), b_eq=r, A_ub=A, b_ub=np.concatenate([np.full(nn, b0), np.full(nn, -b0)]), bounds=[(0, 1)]*nn+[(0, 1)], method="highs")
                if lp.status: raise ValueError(f"no shares in family {f}, group {j} of {J} ({nn} nodes), shares needed {np.round(r/W.sum(0),2)}")
                t = lp.x[:nn]; worst = max(worst, np.abs(t-b0).max())
            x = V[g].T@t; th.update(zip(g, t))
        extra = I[-side(J-1)][J-1]; lvl = len(lev); chf = sorted({c[0] for v in fam[f] for c in kids.get(v, [])}, key=ix.get)
        own = np.zeros(J); below = {c: np.zeros(J) for c in chf}
        for c in chf:
            cw = np.array([D[v] for v in fam[c]]); U = white(cw); cn = {v: i for i, v in enumerate(fam[c])}; sub = [{1: [], -1: []} for _ in range(J)]; b = cw.sum(1)-1; lone = []
            for j, g in enumerate(G):
                ch = [(cn[k], th[i]) for i in g for k in kids.get(fam[f][i], []) if k[0] == c]; rng.shuffle(ch)
                w = np.array([t for _, t in ch]); y = split(w, U[[i for i, _ in ch]]) if ch else []
                for (i, t), fw in zip(ch, y):
                    own[j] += t; below[c][j] += t*b[i]
                    if j: own[j-1] += 1-t; below[c][j-1] += (1-t)*b[i]
                    if fw and j == J-1: lone.append(i)
                    else: sub[j if fw else j-1][-side(j)].append(i)
            ex = [cn[k] for i in extra for k in kids.get(fam[f][i], []) if k[0] == c]; own[J-1] += len(ex); below[c][J-1] += b[ex].sum() if ex else 0; z = 0
            for i in even(lone+ex, U, rng): s = 1 if np.abs(z+U[i]).max() <= np.abs(z-U[i]).max() else -1; z = z+s*U[i]; sub[J-1][s].append(i)
            supply[c] += [(lvl, j, s, [fam[c][i] for i in even(sub[j][s], U, rng)]) for j in range(J) for s in (1, -1)]
        for L in lev: L['below'].pop(f, None)
        lev.append(dict(at=np.arange(J), own=own, below=below)); new = clock()[-1]
        moved = max(moved, float(np.abs(new[:-1]-cut).max())*len(fam[f])/n1); track.append((f, len(fam[f]), J))
        placed += [(lvl, j, 0., side(j), fam[f][i]) for j, g in enumerate(G) for i in g]+[(lvl, J-1, 0., -side(J-1), fam[f][i]) for i in extra]
    T = clock(); items = [(T[l][j], s, v) for l, j, _, s, v in placed]
    for f in names:
        if f not in bearing: items += [(T[l][q]+(T[l][q+1]-T[l][q])*(r+.5)/len(L), s, v) for l, q, s, L in supply[f] for r, v in enumerate(L)]
    assert len(items) == n1; items.sort(key=lambda a: a[0]); lab = {None: 0}; p, q = 1, n1
    for _, s, v in items:
        if s > 0: lab[v] = p; p += 1
        else: lab[v] = q; q -= 1
    assert p == q+1 and len(set(lab.values())) == n1+1
    run.lab, run.items = lab, items
    cnt = np.bincount([abs(lab[v]-lab[par[v]]) for v in par], minlength=n1+1); assert cnt[0] == 0
    return int(np.abs(np.cumsum(cnt)-np.arange(n1+1)).max()), moved, worst, track

SPECS = {
 'three hub families, one family below': [('A', [('U', 1200)]), ('B', [('U', 240)]), ('C', [('U', 120)]), ('k', [('A', (1, 4)), ('B', (4, 20)), ('C', (30, 120))]), ('l', [('k', (2, 9)), ('A', (0, 3))])],
 'the same, one layer more': [('A', [('U', 900)]), ('B', [('U', 180)]), ('k', [('A', (1, 4)), ('B', (4, 40))]), ('m', [('A', (0, 3)), ('B', (3, 9))]), ('g', [('k', (1, 5)), ('m', (2, 7))]), ('l', [('g', (1, 6)), ('m', (0, 4))])],
 'two families that cross': [('A', [('U', 500)]), ('B', [('U', 200)]), ('k', [('A', (4, 12)), ('B', (1, 5))]), ('m', [('A', (1, 3)), ('B', (10, 40))]), ('l', [('k', (3, 12)), ('m', (1, 8))])],
 'very uneven parents': [('A', [('U', 160)]), ('B', [('U', 80)]), ('k', [('A', (20, 900)), ('B', (100, 1500))]), ('l', [('k', (0, 6)), ('B', (0, 900))])],
}
if __name__ == "__main__":
    for a in sys.argv[1:]:
        k, M, seed, mul, grow = map(float, a.split(',')); k, seed, mul = int(k), int(seed), int(mul); nm = list(SPECS)[k]; sp = [(f, [(p, c*mul if p == 'U' else c) for p, c in s]) for f, s in SPECS[nm]]
        fam, par = tree(sp, random.Random(seed)); n = 1+sum(map(len, fam.values()))
        try: e, mv, w, tr = run(fam, par, M, seed, False, grow)
        except ValueError as x: print(f"{nm}: n={n:7d} M {M}: GROUPS TOO SMALL, {x}"); continue
        inner = 1+len({p for p in par.values() if p})
        print(f"{nm:37s} n={n:7d}  M {M:3.0f} x{grow:.0f}  error {e:4d}  (all shares 1/2: {run(fam, par, M, seed, True, grow)[0]:4d})  sqrt(non-leaves) {inner**.5:.0f}  sqrt n {n**.5:.0f}   clock moved by at most {mv:.1f} nodes of the family   moments {' '.join('%s:%d' % (f, J) for f, _, J in tr)}", flush=True)
