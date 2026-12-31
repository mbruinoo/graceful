"""Referee A: src/blurred/DEPTH_LOG.md section 4 built from the text, three layers, lanes that skip a layer.
Choice lemma replaced by greedy balancing (its error is measured).  python3 build.py MODE SEED SIZE M   MODE: text | half | oldclock"""
import sys, numpy as np
from collections import defaultdict
mode, seed, S, M1 = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
rng = np.random.default_rng(seed)
# family: height, {parent family: (lo,hi) children per parent}; 'U' gives a count
spec = {'A': (2, {'U': 300}), 'B': (2, {'U': 120}),
        'k': (1, {'A': (1, 5), 'B': (8, 30), 'U': 100}), 'm': (1, {'A': (0, 2), 'B': (1, 4)}),
        'l': (0, {'k': (0, 6), 'm': (1, 12), 'A': (0, 4), 'U': 200})}       # A->l and U->k skip a layer
fam, par, fof, kids = {}, [], [], defaultdict(list)
for f, (h, src) in spec.items():
    fam[f] = []
    for p, k in src.items():
        ps = [None]*int(k*S) if p == 'U' else []
        if p != 'U':
            for v in fam[p]:
                lo, hi = k; a = rng.random()**2; ps += [v]*int(round(lo+(hi-lo)*a))
        for v in ps:
            c = len(par); par.append(v); fof.append(f); fam[f].append(c); kids[v].append(c)
N = len(par); n1 = N
low_to_high = list(spec)
V = {}
for f in sorted(spec, key=lambda f: spec[f][0]):
    h = spec[f][0]; below = [g for g in spec if spec[g][0] < h]
    for v in fam[f]:
        parts = [np.ones(1)]
        for g in below:
            d = len(V[fam[g][0]]); s = np.zeros((d, d))
            for c in kids[v]:
                if fof[c] == g: s += np.outer(V[c], V[c])
            parts.append(s.ravel())
        V[v] = np.concatenate(parts)
mass = np.zeros(N)
for c in range(N-1, -1, -1):
    if par[c] is not None: mass[par[c]] += 1+mass[c]
def coords(f):
    X = np.array([V[v] for v in fam[f]]); sc = np.abs(X).max(0); X = X[:, sc > 0]/sc[sc > 0]
    Us, s, Vt = np.linalg.svd(X, full_matrices=False); r = int((s > 1e-9*s[0]).sum())
    return Us[:, :r]*np.sqrt(len(fam[f]))
M = {1: M1, 2: 2*M1}
bearing = [f for f in spec if spec[f][0] > 0]
tau = {f: 2*M[spec[f][0]]*n1/len(fam[f]) for f in bearing}
order = sorted(bearing, key=lambda f: -tau[f])
for i, f in enumerate(order):
    for p in spec[f][1]:
        assert p == 'U' or order.index(p) < i, "parent must precede child"
# state: levels[i] = dict(F, at = moments as indices into fine, J, grp, ...); fine = list of moment times in current clock
fine = np.array([0.]); levels = []          # fine[i] time of i-th moment of the finest level; level 0 moment = index 0
info = {}                                   # family -> {x (J,) share of each node, group, stretch ...}
theta = np.ones(N); group = np.full(N, -1); gend = np.zeros(N, int); extra = set()
dstr = np.full(N, -1); dend = np.zeros(N, int); dpos = np.zeros(N)     # draft: stretch of parent family, end, fraction
def lanes_amounts():
    """per level i: array over its intervals of amounts of lanes out of F_i"""
    out = [np.array([sum(1+(0 if fof[c] in treated else mass[c]) for c in kids[None])], float)]
    for L in levels:
        f = L['F']; J = L['J']; a = np.zeros(J)
        w = lambda v: sum(1+(0 if fof[c] in treated else mass[c]) for c in kids[v])
        for v in fam[f]:
            wv = w(v); j = group[v]
            if v in extra: a[J-1] += wv; continue
            if j == J-1: a[J-1] += theta[v]*wv
            else: a[j] += 2*0+theta[v]*wv
            if j > 0: a[j-1] += (1-theta[v])*wv
        out.append(a)
    return out
def clock(own):
    """moment times of every level (index arrays into the finest set)"""
    k = len(levels); nf = len(fine)
    C = [None]*(k+1); C[k] = own[k].copy()
    for i in range(k-1, -1, -1):
        up = parentmap(i+1); C[i] = own[i].copy(); np.add.at(C[i], up, C[i+1])
    T = [np.array([0., n1])]
    for i in range(1, k+1):
        up = parentmap(i); t = np.zeros(len(up)+1); t[-1] = n1
        for q in range(len(T[-1])-1):
            idx = np.where(up == q)[0]; c = C[i][idx]; c = c if c.sum() > 0 else np.ones(len(c))
            t[idx] = T[-1][q]+(T[-1][q+1]-T[-1][q])*(np.cumsum(c)-c)/c.sum()
        T.append(t)
    assert abs(C[0].sum()-n1) < 1e-6*n1, (C[0].sum(), n1)
    return T
def atof(i): return levels[i-1]['at'] if i else np.array([0])
def parentmap(i):
    return np.searchsorted(atof(i-1), atof(i), 'right')-1
def check_uniform(T, own):
    worst = 0
    for i, t in enumerate(T):
        for y in t[1:-1:max(1, len(t)//40)]:
            tot = sum(float((own[j]*np.clip((y-T[j][:-1])/np.maximum(np.diff(T[j]), 1e-12), 0, 1)).sum()) for j in range(len(T)))
            worst = max(worst, abs(tot-y))
    assert worst < 1e-6*n1, ("amount before y is not y", worst)
def balance(vecs, w):
    """0/1 choices close to chances w, signed discrepancy kept small"""
    z = np.zeros(vecs.shape[1]); y = np.zeros(len(w), int)
    for i in range(len(w)):
        a = z+(1-w[i])*vecs[i]; b = z-w[i]*vecs[i]
        y[i] = w[i] > 1-1e-12 or (w[i] > 1e-12 and a@a <= b@b); z = a if y[i] else b
    return y
def spread(idx, vecs):
    """order idx so that prefix sums follow the mean; returns order"""
    X = vecs[idx]-vecs[idx].mean(0); left = np.ones(len(idx), bool); z = np.zeros(X.shape[1]); o = []
    for _ in range(len(idx)):
        c = np.where(left)[0]; q = c[np.argmin(((z+X[c])**2).sum(1))]; left[q] = 0; z += X[q]; o.append(idx[q])
    return o
treated = set(); movelog = []; worst_theta = 0; errE = 0; mins = []
def draft(f, T):
    """drafts in the current clock T; returns node list sorted data (time, end), and Pi as function"""
    U = coords(f); num = {v: i for i, v in enumerate(fam[f])}
    feat = np.zeros((len(fam[f]), 0))
    U2 = np.hstack([U, (U[:, :, None]*U[:, None, :]).reshape(len(U), -1)/np.sqrt(U.shape[1]+1), np.ones((len(U), 1))*2])
    Ue = {v: U2[num[v]] for v in fam[f]}
    vec = np.zeros((N if False else len(fam[f]), U2.shape[1])); vec[:] = U2
    buckets = defaultdict(list); segs = []       # (lo, hi, expected sum of (u,uu) per end as vector)
    for p in spec[f][1]:
        cs = [c for c in fam[f] if (par[c] is None) == (p == 'U') and (p == 'U' or fof[par[c]] == p)]
        if p == 'U':
            ids = [num[c] for c in cs]; e = balance(U2[ids], np.full(len(ids), .5))
            for s in (0, 1): buckets[(0, 0, s, 's')] += [c for c, y in zip(cs, e) if y == s]
            segs.append((0., n1, U2[ids].sum(0)/2)); continue
        i = [L['F'] for L in levels].index(p)+1; J = levels[i-1]['J']; t = T[i]
        ids = [num[c] for c in cs]; pv = [par[c] for c in cs]
        w = np.array([1. if v in extra else theta[v] for v in pv])
        o = np.lexsort((pv, [group[v] if v not in extra else J-1 for v in pv]))
        y = np.zeros(len(cs), int); y[o] = balance(U2[ids][o], w[o])
        exp = np.zeros((J, U2.shape[1]))
        for c, v, yy, th, ui in zip(cs, pv, y, w, ids):
            j = J-1 if v in extra else group[v]; s = j if yy else j-1
            exp[j] += th*U2[ui]
            if j > 0: exp[j-1] += (1-th)*U2[ui]
            buckets[(i, s, 1-gend[v] if s < J-1 else -1, 'x')].append(c)
        exp /= 2
        # last stretch: ends by balance
        last = buckets.pop((i, J-1, -1, 'x'), []); e = balance(U2[[num[c] for c in last]], np.full(len(last), .5)) if last else []
        for c, yy in zip(last, e): buckets[(i, J-1, int(yy), 'same' if yy == gend[par[c]] else 'x')].append(c)
        for j in range(J):
            segs.append((t[j], t[j+1], exp[j]))
    times = {}; 
    for key, cs in buckets.items():
        i, s, e, _ = key; lo, hi = T[i][s], T[i][s+1]
        ids = [num[c] for c in cs]; o = spread(ids, U2)
        for r, q in enumerate(o):
            c = fam[f][q]; dpos[c] = (r+.5)/len(o); dstr[c] = s; dend[c] = e; times[c] = lo+(hi-lo)*dpos[c]
    def Pi(y):
        return sum(v*min(1, max(0, (y-lo)/max(hi-lo, 1e-12))) for lo, hi, v in segs)
    return times, Pi, U, U2, num
for f in order:
    ell = len(levels)+1
    own = lanes_amounts(); T = clock(own); check_uniform(T, own); fine = T[-1][:-1]
    times, Pi, U, U2, num = draft(f, T)
    old = T[-1]; t_new = []; newat_start = []
    for q in range(len(old)-1):
        e = max(1, int((old[q+1]-old[q])/tau[f])); newat_start.append(len(t_new)); t_new += list(old[q]+(old[q+1]-old[q])*np.arange(e)/e)
    for L in levels: L['at'] = np.array(newat_start)[L['at']]
    J = len(t_new); t = np.array(t_new+[n1]); fine = t[:-1]
    lens = np.diff(t); assert lens.min() >= tau[f]/2-1e-6 and lens.max() <= 2*tau[f]+1e-6, ("interval length", lens.min()/tau[f], lens.max()/tau[f])
    at = [[], []]
    for c in fam[f]: at[dend[c]].append((times[c], c))
    for s in (0, 1): at[s].sort()
    def between(s, a, b): return [c for tm, c in at[s] if a <= tm < b]
    P = lambda s, y: sum((U2[num[c]] for tm, c in at[s] if tm < y), np.zeros(U2.shape[1]))
    side = lambda j: j % 2
    d = U.shape[1]; W = {v: V[v] for v in fam[f]}; x = None
    pref = []
    cum = [np.zeros(U2.shape[1]), np.zeros(U2.shape[1])]; ptr = [0, 0]; Pt = [[], []]
    for y in t:
        for s in (0, 1):
            while ptr[s] < len(at[s]) and at[s][ptr[s]][0] < y: cum[s] = cum[s]+U2[num[at[s][ptr[s]][1]]]; ptr[s] += 1
            Pt[s].append(cum[s].copy())
    fe = max(np.abs(Pt[s][j][:d]-Pi(t[j])[:d]).max() for s in (0, 1) for j in range(0, J+1, max(1, J//30))); errE = max(errE, fe)
    print("   ", f, "P-Pi", round(float(fe),1), "Pi(end)-half", round(float(np.abs(Pi(n1)[:d]-U2[:, :d].sum(0)/2).max()),2), "r", d, "|F|", len(fam[f]))
    xs = []
    for j in range(J):
        s = side(j); g = between(s, t[j-1] if j else 0, t[j+1])
        xj = Pt[s][j+1][:d]-Pt[1-s][j][:d]
        ids = [num[c] for c in g]; Ug = U[ids]; lam = t[j]-t[j-1] if j else 0; lam2 = t[j+1]-t[j]
        if j == 0: th = np.ones(len(g))
        elif mode == 'half': th = np.full(len(g), .5)
        else:
            G = Ug.T@Ug; b = lam2/(lam+lam2); w = xj-b*Ug.sum(0); th = b+Ug@np.linalg.solve(G, w)
            worst_theta = max(worst_theta, np.abs(th-b).max()); mins.append(np.linalg.eigvalsh(G)[0]/M[spec[f][0]])
            assert th.min() >= -1e-9 and th.max() <= 1+1e-9, ("share outside [0,1]", f, j, th.min(), th.max(), b)
        for c, h in zip(g, th): group[c] = j; gend[c] = s; theta[c] = h
    ex = between(1-side(J-1), t[J-1], n1+1)
    for c in ex: extra.add(c); gend[c] = 1-side(J-1); theta[c] = 1
    assert all(group[c] >= 0 or c in extra for c in fam[f]), "node in no group"
    # (7)(b): old and new amounts of mass below F before each moment
    mu = mass[fam[f]].mean(); pre = [c for c in fam[f]]
    mv = np.array([mass[c] for c in fam[f]]); cU = np.linalg.lstsq(np.hstack([U]), mv, rcond=None)[0]; assert np.abs(U@cU-mv).max() < 1e-4*(1+mv.max()), "mass not linear in V"
    xm = np.zeros(J); gmass = np.zeros(J)
    for c in fam[f]:
        if c in extra: continue
        xm[group[c]] += theta[c]*mass[c]; gmass[group[c]] += mass[c]
    d0 = 0
    for j in range(1, J):
        newb = 2*xm[:j].sum(); oldb = 2*(Pi(t[j])[:d]@cU); s = side(j-1)
        if mode != 'half': assert abs(newb-2*(Pt[s][j][:d]@cU)) < 1e-6*(1+newb), ("new amount before t_j is not 2 P_s'", newb, 2*(Pt[s][j][:d]@cU))
        d0 = max(d0, abs(newb-oldb))
    levels.append(dict(F=f, J=J, at=np.arange(J))); treated.add(f)
    own = lanes_amounts(); T2 = clock(own)
    if mode != 'oldclock': check_uniform(T2, own)
    move = np.abs(T2[-1]-t).max()
    bound = ell*8*d0*n1/(len(fam[f])*mu) if mu else 0
    movelog.append((f, J, round(move*len(fam[f])/n1, 2), round(bound*len(fam[f])/n1, 1), round(d0/mu, 2) if mu else 0))
    if mode == 'text': assert move <= bound+1e-6, ("clock moved more than (b) allows", move, bound)
    if mode == 'oldclock': T2 = None; levels[-1]['frozen'] = True
    fine = T2[-1][:-1] if T2 else t[:-1]
    if mode == 'oldclock':
        if not hasattr(sys, 'fz'): sys.fz = None
# final clock
own = lanes_amounts()
if mode == 'oldclock':
    # control: never set the clock again; keep the equal cuts
    T = [np.array([0., n1])]
    for i in range(1, len(levels)+1):
        up = parentmap(i); t = np.zeros(len(up)+1); t[-1] = n1
        for q in range(len(T[-1])-1):
            idx = np.where(up == q)[0]; t[idx] = T[-1][q]+(T[-1][q+1]-T[-1][q])*np.arange(len(idx))/len(idx)
        T.append(t)
    try: check_uniform(T, own); print('   control: amount before y is y -- (assert did NOT bite)')
    except AssertionError as e: print('   control bites:', e)
else:
    T = clock(own); check_uniform(T, own)
place = {}
lev = {L['F']: i+1 for i, L in enumerate(levels)}
for f in spec:
    if f in lev:
        i = lev[f]; J = levels[i-1]['J']
        for c in fam[f]: place[c] = (T[i][J-1 if c in extra else group[c]], int(gend[c]))
for f in spec:
    if f not in lev:
        times, Pi, U, U2, num = draft(f, T)
        for c in fam[f]: place[c] = (times[c], int(dend[c]))
# no node leaves the closed parent stretch it was drafted in
for c in range(N):
    p = par[c]
    if p is not None:
        i = lev[fof[p]]; assert T[i][dstr[c]]-1e-6 <= place[c][0] <= T[i][dstr[c]+1]+1e-6, ("left its stretch", fof[c], fof[p])
# planned against placed, per end and lane
def planned_err():
    worst = 0
    for s in (0, 1):
        ts = np.sort([place[c][0] for c in range(N) if place[c][1] == s])
        for y in np.linspace(0, n1, 400):
            worst = max(worst, abs(np.searchsorted(ts, y)-y/2), abs(np.searchsorted(ts, y, 'right')-y/2))
    return worst
dev = planned_err()
items = sorted(range(N), key=lambda c: (place[c][0], c)); lab = {None: 0}; lo, hi = 1, N
for c in items:
    if place[c][1] == 0: lab[c] = lo; lo += 1
    else: lab[c] = hi; hi -= 1
assert len(set(lab.values())) == N+1 and lo == hi+1
cnt = np.bincount([abs(lab[c]-lab[par[c]]) for c in range(N)], minlength=N+1); assert cnt[0] == 0
err = int(np.abs(np.cumsum(cnt)-np.arange(N+1)).max())
print(mode, 'seed', seed, 'n', N+1, {f: len(v) for f, v in fam.items()}, 'M', M1, 'order', order)
print('  error', err, 'sqrt n', int(N**.5), ' end count off', int(dev), ' P-Pi', round(float(errE), 1), ' max |share-b|', round(float(worst_theta), 2), ' min eig Gamma/M', round(float(min(mins, default=0)), 2))
print('  per step (family, moments, moved in nodes of F, (b)-bound, delta0/mu)', movelog)
