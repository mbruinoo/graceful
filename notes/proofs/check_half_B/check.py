#!/usr/bin/env python3
"""Reader B's checks for notes/proofs/below_half_B_31dec.md, written from that page's argument only.
No step of the proof rests on this program.   sh run.sh   (numpy only; parts A-D, E1, E2, E3 run side by side, one thread each)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, sys
PART = sys.argv[1] if len(sys.argv) > 1 else 'all'
from fractions import Fraction as Fr
rng = np.random.default_rng(31122026)

# ---------------------------------------------------------------- A. exponents
def exponents(a, g, b):
    """R<=n^5a, w=n^-ba, omega=n^-ga; every power comparison used, as slack (must be > 0), in units of a (h=1/2a)."""
    H = Fr(1, 2)/a
    return {
     'N/2 > rich pieces':            (H-1)-g,
     'X <= omega S':                 (H-5-g)-1,           # (1-5a-ga)-(1/2+a) = (H-5-g-1)a
     'U+rich <= omega S':            (H-5-g)-(1+g),
     'rich edges at U':              (H-1)-g,
     'r w small':                    b-5,
     'theta small':                  g-25-2*b,
     'omega R^4/w small':            g-20-b,
     '(6) w^3 >> omega R^9':         g-45-3*b,
     'zeta < 1/(400R): omegaR^2/w':  g-10-b,
     'zeta < 1/(400R): theta R^2':   g-35-2*b,
     'last X steps given up':        (H-1)-(H+1+5-(g-25-2*b)),
     'row edges: N w R <= n^(1/2-a)': (-1)-(2-b+5),       # may be 0
     'row edges: N sqrt(theta)R':    (-1)-(2-Fr(g-25-2*b)/2+5),
     'row edges: N G/n':             (-1)-(2-g+20+b),
     'row edges: N omega':           (-1)-(2-g)}
if PART in ('all', 'AD'):
    for nm, (g, b) in {'BELOW_HALF (73, 9)': (73, 9), 'this page (75, 8)': (75, 8)}.items():
        s = exponents(Fr(1, 320), g, b)
        bad = [k for k, v in s.items() if v < 0 or (v == 0 and 'N w R' not in k)]
        print(f"A  powers, {nm}: smallest slack {min(v for k,v in s.items() if 'N w R' not in k)}a, violated: {bad}")
        print("     ", ', '.join(f"{k}: {v}" for k, v in s.items()))

# ---------------------------------------------------------------- B. even row
def model(r, w, m=20000):
    """backward solution on [0,w] (Heun); returns t, ve/vm, Y, vm/beta"""
    t = np.linspace(0, w, m+1); dt = t[1]; Y = np.zeros(m+1)
    f = lambda s, y: 2*(.5+r*(1-s/w)+r*y)/(1-2*s)
    for i in range(m, 0, -1):
        k1 = f(t[i], Y[i]); k2 = f(t[i-1], Y[i]+dt*k1); Y[i-1] = Y[i]+dt*(k1+k2)/2
    return t, .5+r*(1-t/w)+r*Y, Y, 1/(1+r+r*Y[0])
if PART in ('all', 'AD'):
    worst = 0
    for r in (0, .3, 1, 3, 10, 40, 200):
        for w in (1/8, 1/20, 1/100, 1/2000):
            if r*w > 1/8: continue
            t, ve, Y, vm = model(r, w)
            v = .5+ve
            assert Y[0] <= 2*w*(1+r) and (Y >= 0).all() and .8/(1+r) <= vm <= 1/(1+r)+1e-12
            assert (np.diff(v) <= 1e-12).all() and abs(v[-1]-1) < 1e-12 and v[0] <= 1.25*(1+r)+1e-12
            # total speed from the boxes themselves, by direct integration
            I = np.concatenate([[0], np.cumsum((ve[1:]/(1-2*t[1:])+ve[:-1]/(1-2*t[:-1]))*np.diff(t))])
            tot = v+r*t/w+r*I
            worst = max(worst, np.abs(tot*vm-1).max())
            V = np.trapezoid(v, t); assert 1/(2*V+1-2*w) >= .8
    print(f"B  even row, all (r,w) tried: ve>=0, bounds hold, total speed constant to {worst:.1e}")

# ---------------------------------------------------------------- C. order and signs (section 5 proofs, as algorithms)
def null(M):
    u, s, vt = np.linalg.svd(M); return vt[-1]
def steinitz(V):
    k, d = V.shape; idx = list(range(k)); al = np.full(k, (k-d)/k); out = []
    while len(idx) > d:
        kk = len(idx); al = al*(kk-1-d)/(kk-d) if kk > d else al
        while al.min() > 1e-9:           # move to a vertex of the polytope until some coefficient is 0
            fr = np.where(al < 1-1e-9)[0]
            if len(fr) <= d+1: al[np.argmin(al)] = 0; break   # numerical end case
            z = null(np.vstack([V[idx][fr].T, np.ones(len(fr))]))
            with np.errstate(divide='ignore', invalid='ignore'):
                st = np.where(z > 1e-13, (1-al[fr])/z, np.where(z < -1e-13, -al[fr]/z, np.inf)).min()
            al[fr] += st*z; al = np.clip(al, 0, 1)
        j = int(np.argmin(al)); out.append(idx.pop(j)); al = np.delete(al, j)
    return (idx+out[::-1])
def signs(V):
    n, d = V.shape; x = np.zeros(n); fr = []
    for k in range(n):
        fr.append(k)
        while len(fr) > d:
            z = null(V[fr].T); y = x[fr]
            with np.errstate(divide='ignore', invalid='ignore'):
                st = np.where(z > 1e-13, (1-y)/z, np.where(z < -1e-13, (-1-y)/z, np.inf)).min()
            y = y+st*z; x[fr] = y
            new = [i for i in fr if abs(x[i]) < 1-1e-9]
            if len(new) == len(fr): new.remove(fr[int(np.argmax(np.abs(y)))])
            for i in fr:
                if i not in new: x[i] = np.sign(x[i])
            fr = new
    for i in fr: x[i] = 1. if x[i] >= 0 else -1.
    return x
if PART in ('all', 'AD'):
    ws = wg = 0
    for _ in range(12):
        k = int(rng.integers(20, 200)); V = rng.random((k, 3))**3; V = V-V.mean(0); V /= max(1, np.abs(V).max())
        o = steinitz(V); assert sorted(o) == list(range(k)); ws = max(ws, np.abs(np.cumsum(V[o], 0)).max())
        W = rng.uniform(-1, 1, (k, 5)); W[:, 0] = 1; s = signs(W); wg = max(wg, np.abs(np.cumsum(W*s[:, None], 0)).max())
    assert ws <= 3+1e-6 and wg <= 10+1e-6
    print(f"C  order: largest partial sum {ws:.2f} (bound 3); signs: {wg:.2f} (bound 10); 12 random families each")

# ---------------------------------------------------------------- D. counting lemma, exact integers
def err(par, num):
    n = len(par); L = [abs(num[v]-num[par[v]]) for v in range(n) if par[v] >= 0]
    c = np.bincount(L, minlength=n); longer = n-1-np.cumsum(c)
    return int(np.abs(longer-(n-1-np.arange(n))).max())
if PART in ('all', 'AD'):
    cnt = 0
    for _ in range(4000):
        n = int(rng.integers(2, 40)); par = [-1]+[int(rng.integers(max(0, v-int(rng.integers(1, n))), v)) for v in range(1, n)]
        order = rng.permutation(n) if rng.random() < .5 else np.arange(n)
        time = np.empty(n, int); time[order] = np.arange(n)
        low = rng.random(n) < .5; num = np.empty(n, int); p = q = 0; idx = np.empty(n, int)
        for v in order:
            if low[v]: num[v] = p; p += 1
            else: num[v] = n-1-q; q += 1
        good = [v for v in range(1, n) if low[v] != low[par[v]] and time[par[v]] < time[v]]
        oth = [v for v in range(1, n) if v not in set(good)]
        slot = lambda v: n-1-abs(num[v]-num[par[v]])
        assert all(time[par[v]] <= slot(v) <= time[v] for v in good)
        K = np.arange(n+1)
        A = max(sum(time[par[v]] < k <= time[v] for v in good) for k in K)
        B = max(abs(sum(slot(v) < k for v in oth)-sum(time[v] < k for v in oth)) for k in K)
        assert err(par, num) <= 1+A+B; cnt += 1
    print(f"D  counting lemma: error <= 1 + open + |slots-tags|, {cnt} random trees, orders and ends: no failure")

# ---------------------------------------------------------------- E. the whole plan, on real trees
TYPES = [([-1], 1, 1), ([-1, 0], 2, 0), ([-1, 0, 1], 3, 1), ([-1, 0, 0, 0], 4, -2), ([-1, 0, 1, 1, 1], 5, 3)]  # parents, m, nu
def maximum(g, l, r, W, z=None):
    """Lemma 1; boxes = steps l..r-1.  Newton, dense."""
    S = len(g); z = np.maximum(g*2, 1.) if z is None else z.copy()
    def F(z):
        Z = np.concatenate([[0], np.cumsum(z)]); return (W*np.log(Z[r]-Z[l])).sum()+(g*np.log(z)).sum()-z.sum()
    f = F(z)
    for it in range(200):
        c = np.concatenate([[0], np.cumsum(z)]); Z = c[r]-c[l]
        d = np.zeros(S+1); np.add.at(d, l, W/Z); np.add.at(d, r, -W/Z); grad = g/z+np.cumsum(d)[:S]-1
        if np.abs(grad).max() < 1e-12: break
        H = np.zeros((S+1, S+1)); v = W/Z**2
        np.add.at(H, (l, l), v); np.add.at(H, (r, r), v); np.add.at(H, (l, r), -v); np.add.at(H, (r, l), -v)
        H = np.cumsum(np.cumsum(H, 0), 1)[:S, :S]; H[np.diag_indices(S)] += g/z**2
        st = np.linalg.solve(H, grad); s = 1.
        while (z+s*st).min() <= 0 or F(z+s*st) < f-1e-9*abs(f): s /= 2
        z = z+s*st; f = F(z)
    return z, float(np.abs(grad).max())

def make_piece(kind):
    """list of (parent index in piece or -1, sign, [branch types]) in walking order"""
    L = int(rng.integers(5, 10)); st = [[i-1, 1 if i % 2 == 0 else -1, []] for i in range(L)]
    hubs = [2] if kind == 'same' else list(rng.choice(L, 2, replace=False))
    for x in hubs:
        k = 10 if kind == 'same' else int(rng.integers(3, 12))
        st[x][2] = [0]*k if kind == 'same' else list(rng.integers(0, len(TYPES), k))
    out = []; pos = {}
    for i, (p, s, br) in enumerate(st):           # largest branch of the piece's first hub walked with the spine (local)
        pos[i] = len(out); out.append([pos.get(p, -1), s, br])
        if br and i == min(hubs):
            b = max(br, key=lambda t: TYPES[t][1]); br.remove(b); base = len(out)
            for j, q in enumerate(TYPES[b][0]):
                sg = -s if q < 0 else -out[base+q][1]; out.append([pos[i] if q < 0 else base+q, sg, []])
    return out

def build(N, kind, w, theta, evenorder=True, pair=True, seed=0):
    global rng; rng = np.random.default_rng(seed)
    P_ = [make_piece(kind) for _ in range(N)]
    rich = [[[-1, 1, []], [0, -1, [0]*(N//2)], [1, 1, [1]*(N//3)]]]
    stat = lambda pc: (len(pc), sum(TYPES[b][1] for s in pc for b in s[2]), sum(len(s[2]) for s in pc))
    if evenorder:
        V = np.array([stat(p) for p in P_], float); V /= V.max(0); V -= V.mean(0); P_ = [P_[i] for i in steinitz(V)]
        W = np.array([[1, sum(s[1] for s in p), sum(-s[1]*len(s[2]) for s in p), sum(-s[1]*TYPES[b][1] for s in p for b in s[2]),
                       sum(-s[1]*TYPES[b][2] for s in p for b in s[2])] for p in P_], float); W /= np.maximum(1, np.abs(W).max(0))
        sg = signs(W)
    else: sg = np.ones(N)
    # steps: (parent step, sign +1 high / -1 low, branches, zone); zone 0 = U, 1 = rich, 2 = row
    steps = [[-1, -1, list(rng.integers(0, len(TYPES), N//2)), 0], [0, -1, [0]*(N//4), 0]]; tops = []
    for pc in rich:
        o = len(steps)
        for p, s, b in pc: steps.append([0 if p < 0 else o+p, s, list(b), 1])
    for i, pc in enumerate(P_):
        o = len(steps); tops.append(o)
        for p, s, b in pc: steps.append([i % 2 if p < 0 else o+p, int(s*sg[i]), list(b), 2])
    S = len(steps); sign = np.array([s[1] for s in steps]); zone = np.array([s[3] for s in steps])
    c = np.array([len(s[2]) for s in steps], float)
    m = np.array([np.mean([TYPES[b][1] for b in s[2]]) if s[2] else 1 for s in steps])
    nu = np.array([np.mean([TYPES[b][2] for b in s[2]]) if s[2] else 0 for s in steps])
    row0 = int(np.argmax(zone == 2)); SR = S-row0; n = S+int(round((c*m).sum())); nU = int((zone == 0).sum())
    lo = np.where((zone == 2) & (c > 0) & (sign < 0))[0]; hi = np.where((zone == 2) & (c > 0) & (sign > 0))[0]
    r = (c*m)[row0:].sum()/SR
    # pi on a fine grid, handed out by shares of contacts
    t, ve, Y, _ = model(r, w, 4000); v = .5+ve; Vw = np.trapezoid(v, t); tot = 2*Vw+1-2*w
    cum = np.concatenate([[0], np.cumsum((v[1:]+v[:-1])/2*np.diff(t))])
    def V(x): return np.where(x <= w, np.interp(x, t, cum), np.where(x >= 1-w, 2*Vw+1-2*w-np.interp(1-x, t, cum), Vw+x-w))/tot
    G = 400000; x = (np.arange(G)+.5)/G*(1-w); e = (np.arange(G//4)+.5)/(G//4)*w
    wm = np.full(G, .5*(1-w)/G); wx = np.interp(e, t, ve)*w/(G//4)
    A = np.concatenate([V(x), V(x+w), V(e), V(1-e)]); B = np.concatenate([V(x+w), V(x), V(1-e), V(e)]); M = np.concatenate([wm, wm, wx, wx])/tot
    marg = np.abs(np.cumsum(np.histogram(A, 200, (0, 1), weights=M)[0])-np.arange(1, 201)/200).max()
    cl, ch = c[lo].sum(), c[hi].sum(); ia = np.minimum(np.searchsorted(np.cumsum(c[lo])/cl, A), len(lo)-1); ib = np.minimum(np.searchsorted(np.cumsum(c[hi])/ch, B), len(hi)-1)
    X = np.bincount(ia*len(hi)+ib, weights=M, minlength=len(lo)*len(hi)); k = np.where(X > 1e-9)[0]
    ba, bb, xJ = lo[k//len(hi)], hi[k % len(hi)], (1-2*theta)*min(cl, ch)*X[k]
    lJ, rJ = np.minimum(ba, bb), np.maximum(ba, bb)
    h = np.where(c > 0)[0]; Xl = 12
    ls = np.where((h >= S-Xl), S-Xl, np.maximum(h, nU)); rs = np.full(len(h), S)
    rowh = zone[h] == 2
    rho = np.zeros(S); ell = np.where(rowh, 2*theta*c[h], c[h]); z = None; pos_in_h = np.full(S, -1); pos_in_h[h] = np.arange(len(h))
    l, R = np.concatenate([lJ, ls]), np.concatenate([rJ, rs])
    acc = lambda val: np.cumsum(np.bincount(l, val, S+1)-np.bincount(R, val, S+1))[:S]
    for it in range(60):
        z, g = maximum(1+rho, l, R, np.concatenate([xJ*(m[ba]+m[bb]), ell*m[h]]), z)
        T = np.concatenate([[0], np.cumsum(z)]); ka = np.concatenate([2*xJ/(T[rJ]-T[lJ]), ell/(T[rs]-T[ls])])
        nJ = len(xJ)
        sm = acc(ka*np.concatenate([(m[ba]-m[bb])/2, 0*ell])); sn = acc(ka*np.concatenate([(nu[ba]-nu[bb])/2, 0*ell]))
        Bn = 1-acc(ka*np.concatenate([(nu[ba]+nu[bb])/2, nu[h]])); d = (sign+z*sn)/Bn
        D = np.concatenate([[0], np.cumsum(d)]); P, Q = (T-D)/2, (T+D)/2
        used = np.bincount(ba, ka[:nJ]*(Q[rJ]-Q[lJ]), S)+np.bincount(bb, ka[:nJ]*(P[rJ]-P[lJ]), S)
        e2 = np.where(rowh, c[h]-used[h], c[h]); r2 = d*sm
        ch_ = max(np.abs(e2-ell).max(), np.abs(r2-rho).max()); ell, rho = e2, r2
        if (ell <= 0).any(): return dict(bad=f"some l_a <= 0 (min l/c = {(ell/c[h]).min():.3f})", n=n)
        if ch_ < 1e-11: break
    p, q = np.diff(P), np.diff(Q)
    # ----- laws of slots and tags (all boxes but those over the last Xl steps)
    f0, f1, mass, tg0, tg1 = [], [], [], [], []
    def add(i, k, hub, side):      # contacts of hub at step(s) i on `side`, rate k
        s = sign[hub]; H = np.where(s < 0, P[hub], Q[hub]); 
        a0, a1, mm = (Q[i], Q[i+1], q[i]) if side > 0 else (P[i], P[i+1], p[i])
        if side*s < 0: f0.append(H+a0); f1.append(H+a1)
        else: f0.append(n-a1+H); f1.append(n-a0+H)
        mass.append(k*mm); tg0.append(T[i]); tg1.append(T[i+1])
    for j in range(nJ):
        i = np.arange(lJ[j], rJ[j])
        if pair: add(i, ka[j], ba[j], 1); add(i, ka[j], bb[j], -1)
        else: add(i, ka[j], ba[j], 1); add(i, ka[j], bb[j]*0+ba[j], -1)          # control: second hub's contacts put at the first hub
    for j in range(len(h)):
        if h[j] >= S-Xl: continue
        i = np.arange(ls[j], S); hh = h[j]
        if zone[hh] == 0: # planned number of a hub in U: |U|
            a = nU*1.; k_ = ka[nJ+j]
            f0 += [a+Q[i]-0, n-P[i+1]+a]; f1 += [a+Q[i+1], n-P[i]+a]; mass += [k_*q[i], k_*p[i]]; tg0 += [T[i]]*2; tg1 += [T[i+1]]*2
        else: add(i, ka[nJ+j], hh, 1); add(i, ka[nJ+j], hh, -1)
    f0, f1, mass, tg0, tg1 = map(np.concatenate, (f0, f1, mass, tg0, tg1))
    Ks = np.linspace(0, n, 301); law = max(abs((mass*np.clip((K-f0)/np.maximum(f1-f0, 1e-300), 0, 1)).sum()-(mass*np.clip((K-tg0)/(tg1-tg0), 0, 1)).sum()) for K in Ks)
    # ----- rounding (systematic, random offset per hub) and numbering of the real tree
    ev = [(T[i], 0, i, None, None) for i in range(S)]
    for a in h:
        J = np.concatenate([np.where((ba == a) | (bb == a))[0], [nJ+pos_in_h[a]]]); seg = []
        for j in J:
            i = np.arange(l[j], R[j])
            if j < nJ: sd = 1 if ba[j] == a else -1; seg.append((T[i], T[i+1], ka[j]*(q[i] if sd > 0 else p[i]), np.full(len(i), sd)))
            else:
                for sd, y in ((1, q), (-1, p)): seg.append((T[i], T[i+1], ka[j]*y[i], np.full(len(i), sd)))
        s0, s1, ms, sd = map(np.concatenate, zip(*seg)); o = np.argsort(s0, kind='stable'); s0, s1, ms, sd = s0[o], s1[o], ms[o], sd[o]
        cm = np.cumsum(ms); pts = (np.arange(int(c[a]))+rng.random())/c[a]*cm[-1]; ii = np.searchsorted(cm, pts)
        br = list(steps[a][2]); rng.shuffle(br)
        for b, i in zip(br, ii): ev.append((s0[i]+rng.random()*(s1[i]-s0[i]), 1, a, b, sd[i]))
    ev.sort(key=lambda e: (e[0], e[1])); num = []; par = []; stepnode = {}; np_, nq = 0, 0; late = []
    def place(s):
        nonlocal np_, nq
        if s < 0: np_ += 1; return np_-1
        nq += 1; return n-nq
    for (tm, ty, a, b, sd) in ev:
        if ty == 0: stepnode[a] = len(num); num.append(place(sign[a])); par.append(('s', steps[a][0]))
        else:
            o = len(num); sg_ = []
            for j, pp in enumerate(TYPES[b][0]):
                sg_.append(sd if pp < 0 else -sg_[pp]); num.append(place(sg_[-1])); par.append(('s', a) if pp < 0 else ('n', o+pp))
    pr = [(-1 if x == -1 else stepnode[x]) if k_ == 's' else x for k_, x in par]
    assert sorted(num) == list(range(n)) and len(pr) == n and pr.count(-1) == 1
    tops_y = T[np.array(tops)]
    return dict(n=n, S=S, boxes=nJ, it=it+1, change=ch_, grad=g, total=abs(T[-1]-n), minpq=min(p.min(), q.min()), used=np.abs(used[h][rowh]+ell[rowh]-c[h][rowh]).max(),
                lrange=((ell/c[h])[rowh].min(), (ell/c[h])[rowh].max()), rho=np.abs(rho).max(), D=np.abs(D).max(), law=law, contacts=mass.sum(), marg=marg, zmax=z.max(),
                even=np.abs(np.arange(1, N+1)-N*tops_y/n).max(), err=err(pr, num))
small = ((60, 'same', .04), (60, 'mixed', .12), (150, 'mixed', .08)); big = ((300, 'mixed', .05),)
for N, kind, th in {'E1': small, 'E2': big, 'E3': big, 'all': small+big}.get(PART, ()):
    for seed in {'E2': (1,), 'E3': (2,)}.get(PART, (1, 2)):
        r = build(N, kind, .1, th, seed=seed)
        if 'bad' in r: print(f"E  N={N} {kind} theta={th}: {r['bad']}"); continue
        print(f"E  N={N} {kind:5s} n={r['n']} steps={r['S']} boxes={r['boxes']} rounds={r['it']} | sum z-n {r['total']:.0e}, min(p,q) {r['minpq']:.3f}, l/c {r['lrange'][0]:.3f}..{r['lrange'][1]:.3f} (theta {th}),"
              f" |rho| {r['rho']:.3f}, |D| {r['D']:.1f} | slot law - tag law {r['law']:.0e} of {r['contacts']:.0f} contacts | row pieces off even {r['even']:.1f} | error of the tree {r['err']}, sqrt n {r['n']**.5:.0f}")
        assert r['total'] < 1e-6 and r['minpq'] >= 0 and r['law'] < 1e-6 and r['marg'] < 5e-3
if PART in ('all', 'E1'):
    r = build(150, 'mixed', .1, .08, evenorder=False, seed=1); print("E  control, no even order and no signs:", r.get('bad') or f"l/c {r['lrange']}, |D| {r['D']:.1f}, error {r['err']}")
    r = build(150, 'mixed', .1, .08, pair=False, seed=1); print(f"E  control, both halves of a box at one hub: slot law - tag law {r['law']:.1f} contacts (must not be 0)")

# ---------------------------------------------------------------- F. Theorem 2 with no step after U (a star, and the like)
if PART in ('all', 'AD'):
    rng = np.random.default_rng(7); starerr = lawF = 0; worst = 0.
    for case in range(206):
        star = case < 6; k = 1 if star else int(rng.integers(1, 6))
        br = [0]*(1, 2, 3, 10, 100, 2500)[case] if star else list(rng.integers(0, len(TYPES), int(rng.integers(1, 400))))
        c = len(br); m = np.mean([TYPES[b][1] for b in br]); nu = np.mean([TYPES[b][2] for b in br]); n = k+int(round(c*m))
        g = np.ones(k); z, gr = maximum(g, np.array([k-1]), np.array([k]), np.array([c*m])); T = np.concatenate([[0], np.cumsum(z)])
        ka = c/z[-1]; d = np.r_[-np.ones(k-1), -1/(1-ka*nu)]; p, q = (z-d)/2, (z+d)/2
        assert abs(T[-1]-n) < 1e-7*n and min(p.min(), q.min()) > -1e-7*n
        s = k-1.; Pn = p.sum(); Qn = q.sum()                       # hub planned at time and number k-1
        for K in np.linspace(0, n, 101):                          # slots: s..s+Q(n) at rate ka (high), s+Q(n)..n (low)
            sl = ka*(np.clip(K-s, 0, Qn)+np.clip(K-(n-Pn+s), 0, Pn-s)); lawF = max(lawF, abs(sl-ka*max(0, K-s)))
        cut = np.sort(s+(n-s)*(np.arange(c)+rng.random())/c); high = (np.arange(c)+rng.random())*q[-1]/z[-1] % 1 < q[-1]/z[-1]-1e-9
        num = list(range(k)); par = list(range(-1, k-1)); lo, hi = k, 0; rng.shuffle(br)
        for b, up in zip(br, high):
            o = len(num); side = []
            for pp in TYPES[b][0]:
                side.append(bool(up) if pp < 0 else not side[pp])
                if side[-1]: hi += 1; num.append(n-hi)
                else: num.append(lo); lo += 1
                par.append(int(rng.integers(k)) if pp < 0 else o+pp)
        assert sorted(num) == list(range(n)); e = err(par, num)
        if star: starerr = max(starerr, e)
        else: worst = max(worst, e/n**.5)
    assert starerr == 0 and lawF < 1e-6
    print(f"F  no step after U: 6 stars to 2,501 nodes, error {starerr}; 200 random trees, laws agree to {lawF:.0e}, largest error {worst:.2f} sqrt n")
