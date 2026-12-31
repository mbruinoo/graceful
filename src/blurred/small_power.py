"""SMALL_POWER.md: any tree as a tree of small node sets of bounded depth, each set placed at one moment.  sh small_power.sh"""
import sys, random
import numpy as np
from scipy.optimize import linprog
from every_depth import even, white as white0

def white(V): return white0(V[:, V.max(0) > 0])          # drop entries that are 0 on the whole family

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

def run(fam, par, own_, top, M, seed, half=False, grow=1.):
    """fam: families of node sets; own_[v] = (nodes of colour 0, of colour 1, edges inside, edges to the parent set); top = the set at time 0 (two colours)"""
    rng = random.Random(seed); names = list(fam); kids = {}; sz = {v: own_[v][0]+own_[v][1] for v in own_}; n1 = sum(sz.values())
    for v, p in par.items(): kids.setdefault(p, []).append(v)
    bearing = [f for f in names if any(v in kids for v in fam[f])]
    ix = {f: i for i, f in enumerate(names)}; D = {}; W = {}; mass = {}; chd = {f: [] for f in names}
    for v, p in par.items():
        if p and v[0] not in chd[p[0]]: chd[p[0]].append(v[0])
    for f in reversed(names):                                              # W: itself; for each family of children the sum of their W (so every route down has its own entry)
        dim = {c: len(W[fam[c][0]]) for c in chd[f]}
        for v in fam[f]:
            part = {c: np.zeros(dim[c]) for c in chd[f]}
            for c in kids.get(v, []): part[c[0]] += W[c]
            W[v] = np.concatenate([[1., *own_[v]]]+[part[c] for c in chd[f]]); D[v] = W[v]; mass[v] = sz[v]+sum(mass[c] for c in kids.get(v, []))
    parents = {f: {par[v][0] for v in fam[f] if par[v]} for f in names}; kap = {}
    for f in names: kap[f] = max([len(fam[f])]+[kap[p] for p in parents[f]])
    ht = {}
    for f in reversed(names): ht[f] = max([0]+[1+ht[c] for c in names if f in parents[c]])
    for f in names: kap[f] /= grow**(ht[f]-1)                              # groups larger by a factor grow for each layer further up
    order = sorted(bearing, key=lambda f: (kap[f], ix[f]))
    lev = [dict(at=np.array([0]), own=np.array([float(sum(sz[v] for v in kids[None]))]), below={})]          # level 0: children of U over all time
    supply = {f: [] for f in names}
    for f in names:
        top_ = [v for v in fam[f] if par[v] is None]
        if not top_: continue
        U = white(np.array([D[v] for v in fam[f]])); num = {v: i for i, v in enumerate(fam[f])}; z = 0; E = {1: [], -1: []}
        for i in even([num[v] for v in top_], U, rng): s = 1 if np.abs(z+U[i]).max() <= np.abs(z-U[i]).max() else -1; z = z+s*U[i]; E[s].append(fam[f][i])
        supply[f] += [(0, 0, s, E[s]) for s in E]; lev[0]['below'][f] = np.array([sum(mass[v]-sz[v] for v in top_)])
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
                q = W.shape[1]; I1 = np.eye(q)/nn                      # nearest shares: exact when they exist, else the miss is recorded
                lp = linprog([0]*nn+[.01]+[1]*(2*q), A_eq=np.hstack([W.T/nn, np.zeros((q, 1)), I1*nn, -I1*nn]), b_eq=r/nn, A_ub=np.hstack([A, np.zeros((2*nn, 2*q))]), b_ub=np.concatenate([np.full(nn, b0), np.full(nn, -b0)]), bounds=[(0, 1)]*nn+[(0, 1)]+[(0, None)]*(2*q), method="highs")
                if lp.status: raise ValueError(f"linear program failed: {lp.message}")
                t = lp.x[:nn]; miss = float((lp.x[nn+1:nn+1+q]+lp.x[nn+1+q:]).max()); worst = max(worst, miss)
            x = V[g].T@t; th.update(zip(g, t))
        extra = I[-side(J-1)][J-1]; lvl = len(lev); chf = sorted({c[0] for v in fam[f] for c in kids.get(v, [])}, key=ix.get)
        own = np.zeros(J); below = {c: np.zeros(J) for c in chf}
        for c in chf:
            cw = np.array([D[v] for v in fam[c]]); U = white(cw); cn = {v: i for i, v in enumerate(fam[c])}; sub = [{1: [], -1: []} for _ in range(J)]; b = np.array([mass[v]-sz[v] for v in fam[c]]); o = np.array([sz[v] for v in fam[c]], float); lone = []
            for j, g in enumerate(G):
                ch = [(cn[k], th[i]) for i in g for k in kids.get(fam[f][i], []) if k[0] == c]; rng.shuffle(ch)
                w = np.array([t for _, t in ch]); y = split(w, U[[i for i, _ in ch]]) if ch else []
                for (i, t), fw in zip(ch, y):
                    own[j] += t*o[i]; below[c][j] += t*b[i]
                    if j: own[j-1] += (1-t)*o[i]; below[c][j-1] += (1-t)*b[i]
                    if fw and j == J-1: lone.append(i)
                    else: sub[j if fw else j-1][side(j)].append(i)
            ex = [cn[k] for i in extra for k in kids.get(fam[f][i], []) if k[0] == c]; own[J-1] += o[ex].sum() if ex else 0; below[c][J-1] += b[ex].sum() if ex else 0; z = 0
            for i in even(lone+ex, U, rng): s = 1 if np.abs(z+U[i]).max() <= np.abs(z-U[i]).max() else -1; z = z+s*U[i]; sub[J-1][s].append(i)
            supply[c] += [(lvl, j, s, [fam[c][i] for i in even(sub[j][s], U, rng)]) for j in range(J) for s in (1, -1)]
        for L in lev: L['below'].pop(f, None)
        lev.append(dict(at=np.arange(J), own=own, below=below)); new = clock()[-1]
        moved = max(moved, float(np.abs(new[:-1]-cut).max())*len(fam[f])/n1); track.append((f, len(fam[f]), J))
        placed += [(lvl, j, 0., side(j), fam[f][i]) for j, g in enumerate(G) for i in g]+[(lvl, J-1, 0., -side(J-1), fam[f][i]) for i in extra]
    T = clock(); items = [(T[l][j], s, v) for l, j, _, s, v in placed]
    for f in names:
        if f not in bearing: items += [(T[l][q]+(T[l][q+1]-T[l][q])*(r+.5)/len(L), s, v) for l, q, s, L in supply[f] for r, v in enumerate(L)]
    items.sort(key=lambda a: a[0]); run.track = track; return items, moved, worst, track

def cut(adj, C, contacts, k):
    """C a connected set, contacts <= 2 of its nodes. S: contains the contacts, at most 2(k+2) nodes, parts of C-S have <= |C|/k nodes and touch at most 2 nodes of S"""
    if len(C) <= 2*k+4: return set(C), []
    root = contacts[0] if contacts else C[0]; inC = set(C); order, up = [root], {root: None}
    for v in order:
        for w in adj[v]:
            if w in inC and w != up[v]: up[w] = v; order.append(w)
    S = set(contacts) | {root}; left = {}; marks = {}
    for v in reversed(order):
        left[v] = 1+sum(left[w] for w in adj[v] if w in inC and up.get(w) == v)
        if left[v] > len(C)/k: S.add(v)
        if v in S: left[v] = 0
        br = sum(marks[w] for w in adj[v] if w in inC and up.get(w) == v)
        if br >= 2: S.add(v); left[v] = 0
        marks[v] = int(v in S or br > 0)
    parts = []; seen = set(S)
    for v in order:
        if v not in seen:
            P = [v]; seen.add(v)
            for x in P:
                for w in adj[x]:
                    if w in inC and w not in seen: seen.add(w); P.append(w)
            parts.append(P)
    return S, parts

def layers(adj, k):
    n = len(adj); colour = {0: 0}; q = [0]
    for v in q:
        for w in adj[v]:
            if w not in colour: colour[w] = 1-colour[v]; q.append(w)
    sets, par, depth, stack = [], [], [], [(list(range(n)), [], None, 0)]
    where = {}
    while stack:
        C, con, p, d = stack.pop(); S, parts = cut(adj, C, con, k); i = len(sets); sets.append(sorted(S)); par.append(p); depth.append(d)
        for v in S: where[v] = i
        for P in parts:
            inP = set(P); c = sorted({x for x in P for w in adj[x] if w in S}); e = sum(w in S for x in P for w in adj[x])
            assert e <= 2 and len(P) <= len(C)/k+1e-9, (e, len(P), len(C)); stack.append((P, c, i, d+1))
    assert len(where) == n
    return sets, par, depth, where, colour

def number(adj, k, M, seed, half=False, few=60, grow=1., flip=False):
    n = len(adj); sets, par, depth, where, colour = layers(adj, k); m = len(sets); h = [0]*m
    for i in reversed(range(m)):
        if par[i] is not None: h[par[i]] = max(h[par[i]], h[i]+1)
    own = {}
    for i, S in enumerate(sets):
        T = set(S); a = sum(colour[v] == 0 for v in S); ins = sum(w in T for v in S for w in adj[v])//2
        con = 0 if par[i] is None else sum(where[w] == par[i] for v in S for w in adj[v]); own[i] = (a, len(S)-a, ins, con)
    ex = [0]*m; bound = 2*k+4
    for i in range(m):
        if par[i] is not None: ex[par[i]] += own[i][3]-1
    for i, S in enumerate(sets): assert len(S) <= bound and ex[i] == len(S)-1-own[i][2] and (par[i] is None or 1 <= own[i][3] <= 2)      # the identity (1)
    top = {0}; key = lambda i: f"h{h[i]}c{own[i][3]}"
    while True:                                                            # rare kinds go to time 0
        cnt = {}
        for i in range(m):
            if i not in top: cnt[key(i)] = cnt.get(key(i), 0)+1
        new = [i for i in range(m) if i not in top and cnt[key(i)] < few and h[i] > 0]
        if not new: break
        top |= set(new)
    fam = {}; idn = {}
    for i in sorted(range(m), key=lambda i: -h[i]):
        if i not in top: f = key(i); L = fam.setdefault(f, []); idn[i] = (f, len(L)); L.append(idn[i])
    P = {idn[i]: (None if par[i] in top else idn[par[i]]) for i in idn}; O = {idn[i]: own[i] for i in idn}; back = {idn[i]: i for i in idn}
    items, moved, worst, track = run(fam, P, O, top, M, seed, half, grow)
    lab = {}; p, q = 0, n-1
    for i, s in [(i, 1) for i in sorted(top)]+[(back[v], s*(-1)**(flip*depth[back[v]])) for _, s, v in items]:
        for v in sets[i]:
            if (colour[v] == 0) == (s > 0): lab[v] = p; p += 1
            else: lab[v] = q; q -= 1
    assert p == q+1 and sorted(lab.values()) == list(range(n))
    L = np.bincount([abs(lab[v]-lab[w]) for v in range(n) for w in adj[v] if v < w], minlength=n); assert L[0] == 0
    return int(np.abs(np.cumsum(L)-np.arange(n)).max()), dict(depth=max(depth), sets=m, biggest=max(map(len, sets)), top=sum(len(sets[i]) for i in top), moved=moved, miss=worst, track=track), lab

def make(kind, a, rng):
    adj = [[]]
    def add(p): adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    if kind == 'paths':                                                   # a paths of about 300 nodes at one node
        for _ in range(a):
            v = 0
            for _ in range(rng.randint(250, 350)): v = add(v)
    if kind == 'one path':
        v = 0
        for _ in range(a-1): v = add(v)
    if kind == 'loaded path':                                             # one long path, every node a hub with uneven leaves
        v = 0
        for _ in range(a):
            v = add(v); u = add(v)
            for _ in range(rng.randint(0, 12)): add(u)
    if kind == 'random':
        for i in range(1, a): add(rng.randrange(i))
    if kind == 'long random':                                             # parent among the last 30
        for i in range(1, a): add(rng.randrange(max(0, i-30), i))
    if kind == 'loaded paths':
        for _ in range(a):
            v = 0; big = rng.choice([1, 6])
            for _ in range(rng.randint(100, 160)):
                v = add(v)
                for _ in range(rng.randint(0, big)): add(v)
    return adj

if __name__ == "__main__":
    for a in sys.argv[1:]:
        kind, size, k, M, seed = a.split(','); adj = make(kind, int(size), random.Random(int(seed)))
        try: e, d, _ = number(adj, int(k), float(M), int(seed))
        except ValueError as x: print(f"{kind:13s} n={len(adj):7d} k {k} M {M}: GROUPS TOO SMALL, {x}"); continue
        c1 = number(adj, int(k), float(M), int(seed), flip=True)[0]
        print(f"{kind:13s} n={len(adj):7d}  k {k:3s} M {M:3s} error {e:5d}  (parts turned over: {c1:6d})  sqrt n {len(adj)**.5:.0f}  depth {d['depth']}  sets {d['sets']}  largest set {d['biggest']}  nodes at time 0: {d['top']}  largest miss {d['miss']:.2f}   moments {' '.join('%s:%d' % (f, J) for f, _, J in d['track'])}", flush=True)
