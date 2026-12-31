"""Reader B's own check of depth_log_B_31dec.md: tree -> families FOUND by sorting -> plan with the clock -> numbers -> error.
Nothing is imported from the writer or from A. Small numbers stand in for L, M, N0.   python3 whole.py KIND SEED SIZE M L [half|noclock]"""
import sys, numpy as np
from scipy.optimize import linprog
KIND, SEED, SIZE, M, L = sys.argv[1], *map(int, sys.argv[2:6]); CTRL = sys.argv[6] if len(sys.argv) > 6 else ""
rng = np.random.default_rng(SEED)

# ---- trees: layer by layer, each node with a random number of children; heights mix, so lanes skip
def tree():
    par = [-1]; layer = [0]
    def heavy(lo, hi, k): return np.exp(rng.uniform(np.log(lo), np.log(hi+1), k)).astype(int)
    prof = {"d3": [None, (1, 40), (1, 30)], "d3wild": [None, (1, 150), (1, 60)], "d3even": [None, (6, 6), (5, 5)],
            "d4": [None, (1, 5), (1, 5), (1, 16)], "d2": [None, (1, 400)], "two": [None, (1, 4), (1, 12)]}[KIND]
    for i, p in enumerate(prof):
        if p is None: k = np.array([SIZE])
        else:
            k = heavy(p[0], p[1], len(layer))
            if KIND != "d3even" and i > 1: k[rng.random(len(k)) < .3] = 0           # some nodes stop early
        if KIND == "two" and i: big = rng.random(len(k)) < .06; k[big] = heavy(*((60, 90) if i == 1 else (300, 500)), big.sum())   # two sorts of nodes: two families of one height
        base = len(par); ps = np.repeat(layer, k); par += list(ps); layer = list(range(base, len(par)))
    return np.array(par)
par = tree(); n = len(par); height = np.zeros(n, int)
for v in range(n-1, 0, -1): height[par[v]] = max(height[par[v]], height[v]+1)
D = height[0]; N0 = 6*M

# ---- section 2: sorting, from the bottom up
fam = np.full(n, -1); V = []; nodes = []; hgt = []; row = np.zeros(n, int); inU = np.zeros(n, bool); inU[0] = True
def basis(X):
    X = X/np.sqrt((X**2).mean(0)).clip(1e-300); U, s, _ = np.linalg.svd(X, full_matrices=False); k = (s > 1e-8*s[0]).sum(); return U[:, :k]
for h in range(D):
    P = np.where((height == h) & ~inU)[0]; cols = [np.ones(len(P))]; at = np.full(n, -1); at[P] = np.arange(len(P))
    for g in range(len(nodes)):
        c = nodes[g]; ok = at[par[c]] >= 0
        if not ok.any(): continue
        W = V[g][ok]; q = at[par[c[ok]]]
        for i in range(W.shape[1]):
            for j in range(i, W.shape[1]): cols.append(np.bincount(q, W[:, i]*W[:, j], len(P)))
    X = np.array(cols).T; left = np.arange(len(P))
    while len(left) >= N0:
        F = left
        while True:
            if len(F) < N0//2: break
            lev = (basis(X[F])**2).sum(1); bad = lev > L/len(left)
            if not bad.any(): break
            cut = np.sort(lev[bad])[-max(1, bad.sum()//5)]; F = F[lev < cut]
        if len(F) < N0//2: break                                                    # numbers too small: rest to Z
        Y = X[F]; Q = basis(Y); piv = [];                                            # keep independent columns only
        Ys = Y/np.sqrt((Y**2).mean(0)).clip(1e-300); R_ = Ys.copy()
        while len(piv) < Q.shape[1]:
            nr = (R_**2).sum(0); p = int(nr.argmax()) if piv else 0; q = R_[:, p]/np.sqrt(nr[p]); R_ = R_-np.outer(q, q@R_); piv.append(p)
        fam[P[F]] = len(nodes); row[P[F]] = np.arange(len(F)); nodes.append(P[F]); V.append(Y[:, piv]); hgt.append(h); left = np.setdiff1d(left, F)
    inU[P[left]] = True
R = len(nodes); Ucount = inU.sum(); n1 = n-Ucount
mass = np.zeros(n)
for v in range(n-1, 0, -1):
    if not inU[v]: mass[par[v]] += 1+mass[v]
mean = lambda g: mass[nodes[g]].mean()
inner = [g for g in range(R) if mean(g) > 0]; outer = [g for g in range(R) if mean(g) == 0]
lanes = {(-1 if inU[p] else fam[p], fam[c]) for c, p in enumerate(par) if c and not inU[c]}
Mg = {g: M*1.5**(hgt[g]-1) for g in inner}; tau = {g: 2*Mg[g]*n1/len(nodes[g]) for g in inner}
for g in sorted(inner, key=lambda g: hgt[g]):                                        # coarser parents first; M raised where the small numbers need it
    for (f, c) in lanes:
        if f == g and c in tau and tau[g] <= 1.01*tau[c]: Mg[g] *= 1.02*tau[c]/tau[g]; tau[g] = 2*Mg[g]*n1/len(nodes[g])
order = sorted(inner, key=lambda g: -tau[g]); lev = {g: i+1 for i, g in enumerate(order)}
for (f, c) in lanes: assert f < 0 or c in outer or lev[f] < lev[c]
for g in inner:
    if tau[g] > n1/2: sys.exit("skip: family too small")
skip = sum(f >= 0 and hgt[f] > hgt[c]+1 for f, c in lanes); info = f"{KIND} seed {SEED} n {n} layers {D} families {R} (inner {len(inner)}) |U+Z| {Ucount} dim {max(v.shape[1] for v in V)} lanes {len(lanes)} ({skip} skip)"

# ---- section 4: plan
T = [np.array([0])]; time = np.array([0.]); w = [{}]; end = np.zeros(n, int); draft = np.zeros(n); when = np.zeros(n); grp = np.zeros(n, int); th = np.zeros(n)
def tm(i): return np.append(time[T[i]], n1)
def amounts(i, g):                                                                    # lanes out of family g (level i), or out of U
    J = len(T[i]); par_in = inU if g < 0 else fam == g; c = np.where(~inU & np.r_[False, par_in[par[1:]]])[0]; p = par[c]; out = {}
    for G in np.unique(fam[c]):
        s = fam[c] == G; f, j, t = c[s], (np.zeros(s.sum(), int) if g < 0 else grp[p[s]]), (np.ones(s.sum()) if g < 0 else th[p[s]])
        A = lambda x: np.bincount(j, t*x, J)+np.bincount(np.maximum(j-1, 0), (1-t)*x, J)
        out[G] = [A(np.ones(len(f))), A(mass[f])]
    return out
def total(i): return sum((a+b for a, b in w[i].values()), np.zeros(len(T[i])))
def clock():
    global time
    l = len(T)-1; C = [None]*(l+1); C[l] = total(l)
    pos = [np.searchsorted(old_rank[T[i+1]], old_rank[T[i]]) for i in range(l)]
    for i in range(l-1, -1, -1): C[i] = total(i)+np.add.reduceat(C[i+1], pos[i])
    assert abs(C[0][0]-n1) < 1e-6*n1; new = time.copy()
    for i in range(l):
        b = np.append(new[T[i]], n1); k = np.repeat(np.arange(len(T[i])), np.diff(np.append(pos[i], len(T[i+1])))); c = np.r_[0, np.cumsum(C[i+1])]
        S = np.add.reduceat(C[i+1], pos[i]); assert (S > 0).all(); new[T[i+1]] = b[k]+(b[k+1]-b[k])*(c[:-1]-c[pos[i]][k])/S[k]
    time = new
def vdc(i):
    x = np.zeros(len(i)); f = .5; i = i.copy()
    while i.any(): x += f*(i & 1); i >>= 1; f /= 2
    return x
def coords(g): Q = basis(V[g]); return Q*np.sqrt(len(Q))
kind = np.full(n, 0)
def drafts(G, isinner):
    c_all = nodes[G]; u_all = coords(G) if isinner else np.ones((len(c_all), 1))
    for f in sorted({-1 if inU[p] else fam[p] for p in par[c_all]}):
        s = (inU[par[c_all]] if f < 0 else fam[par[c_all]] == f); c = c_all[s]; u = u_all[s]; p = par[c]; i = 0 if f < 0 else lev[f]; J = len(T[i]); b = tm(i)
        key = u[:, -1]+1e-3*u[:, 0]
        if f < 0: st = np.zeros(len(c), int); last = np.ones(len(c), bool)
        else:
            o = np.lexsort((key, grp[p])); front = np.zeros(len(c), bool); e = np.zeros(u.shape[1]); t = th[p]
            if isinner:
                E2 = [np.zeros(u.shape[1]), np.zeros(u.shape[1])]
                for q in o:
                    e = E2[end[p[q]]]; a1, a0 = e+(1-t[q])*u[q], e-t[q]*u[q]; front[q] = a1@a1 < a0@a0; e[:] = a1 if front[q] else a0
            else:
                for a in (0, 1):
                    oo = o[end[p[o]] == a]; r = np.floor(np.cumsum(t[oo])+.5); front[oo] = np.diff(np.r_[0, r]) > .5
            st = grp[p]-1+front; st = np.maximum(st, 0); last = st == J-1
        a = 1-end[p]; k = np.where(last, 2+end[p], a)                                 # group of children spread together
        o = np.lexsort((key, k, st)); ks = st[o]*4+k[o]; first = np.r_[True, ks[1:] != ks[:-1]]; idx = np.arange(len(o))-np.maximum.accumulate(np.where(first, np.arange(len(o)), 0))
        cnt = np.diff(np.r_[np.where(first)[0], len(o)]); cnt = np.repeat(cnt, cnt); la = last[o]
        ends = a[o].copy(); ends[la] = idx[la] & 1
        m = np.where(la, idx >> 1, idx); fr = (vdc(m)+.618*(st[o] % 977)) % 1 if isinner else (m+.5)/np.where(la, (cnt+1-(idx & 1))//2, cnt)
        end[c[o]] = ends; draft[c[o]] = b[st[o]]+fr*(b[st[o]+1]-b[st[o]])
w[0] = amounts(0, -1); old_rank = np.array([0]); moved = 0.; lenlo, lenhi, lp, amtmax = 9, 0, 0, 0.
for l, g in enumerate(order, 1):
    drafts(g, True); b = tm(l-1); k = np.maximum(1, np.floor(np.diff(b)/tau[g])).astype(int); ids = []; tn = list(time)
    for q in range(len(k)):
        ids.append(T[-1][q])
        for a in range(1, k[q]): ids.append(len(tn)); tn.append(b[q]+(b[q+1]-b[q])*a/k[q])
    time = np.array(tn); T.append(np.array(ids)); old_rank = time.copy(); w.append({}); t = tm(l); J = len(ids); ln = np.diff(t)/tau[g]; lenlo, lenhi = min(lenlo, ln.min()), max(lenhi, ln.max())
    v = nodes[g]; q = np.clip(np.searchsorted(t, draft[v], "right")-1, 0, J-1); j = np.where(q % 2 == end[v], q, q+1); th[v] = 1.; j[j == J] = J-1; extra = (j % 2 != end[v]); grp[v] = j
    u = coords(g); x = None
    byg = [[] for _ in range(J)]
    for a in np.where(~extra)[0]: byg[j[a]].append(a)
    for a in range(J):
        W = u[byg[a]]
        if a == 0: x = W.sum(0); continue
        s = W.sum(0); goal = s-x; bb = (t[a+1]-t[a])/(t[a+1]-t[a-1])
        if CTRL == "half": tt = np.full(len(W), .5)
        else:
            tt = bb+W@np.linalg.lstsq(W.T@W, goal-bb*s, rcond=1e-10)[0]; bad = np.abs(tt@W-goal).max() > 1e-6*len(W)
            if bad or tt.min() < 0 or tt.max() > 1:
                lp += 1; rr = linprog(np.zeros(len(W)), A_eq=W.T, b_eq=goal, bounds=(0, 1)) if len(W) else None
                if rr is None or rr.status: sys.exit(info+": no shares, groups too small")
                tt = rr.x
        th[v[byg[a]]] = tt; x = goal
    was = time[T[l]].copy(); oldbelow = {i: w[i][g][1].copy() for i in range(l) if g in w[i]}
    if CTRL == "":                                                                    # (b): old amount before t_j is 2*Pi, new is 2*P of the end of g_(j-1)
        new = np.r_[0, np.cumsum(sum(a+b for a, b in amounts(l, g).values()))][:J]; ps = np.array([2*mass[v][(end[v] == (jj+1) % 2) & (draft[v] < t[jj])].sum() for jj in range(J)])
        assert np.abs(new-ps).max() < 1e-6*n1
    w[l] = amounts(l, g)
    for i in range(l):
        if g in w[i]: w[i][g][1] = 0*w[i][g][1]
    if CTRL != "noclock": clock()
    moved = max(moved, np.abs(time[T[l]]-was).max()*len(v)/n1)
    assert (np.diff(tm(l)) > 0).all()
# (6): amount before y is y
ys = np.sort(np.r_[rng.uniform(0, n1, 400), time]); am = np.zeros(len(ys))
for i in range(len(T)): am += np.interp(ys, tm(i), np.r_[0, np.cumsum(total(i))])
gap6 = np.abs(am-ys).max()
if CTRL == "": assert gap6 < 1e-6*n1
for g in outer: drafts(g, False); when[nodes[g]] = draft[nodes[g]]
for l, g in enumerate(order, 1): when[nodes[g]] = time[T[l]][grp[nodes[g]]]
# children stay in the closed stretch of their parent
for g in order:
    c = np.where(~inU & np.r_[False, (fam[par[1:]] == g)])[0]; b = tm(lev[g]); j = grp[par[c]]
    assert (when[c] >= b[np.maximum(j-1, 0)]-1e-6).all() and (when[c] <= b[j+1]+1e-6).all()
# ---- numbers
seq = np.r_[np.where(inU)[0], (o := np.lexsort((draft, when)))[~inU[o]]]; e = end[seq]; num = np.zeros(n, int)
num[seq] = np.where(e == 0, np.cumsum(e == 0)-1, n-np.cumsum(e == 1)); assert len(set(num)) == n and num.min() == 0
lens = np.sort(np.abs(num[1:]-num[par[1:]])); err = np.abs(lens-np.arange(1, n)).max()
# ---- section 5 measured: delta, Delta and the bound
fc = seq[Ucount:]; pl = when[fc]; delta = 0
for a in (0, 1):
    z = np.sort(pl[end[fc] == a]); k = np.arange(len(z)); delta = max(delta, np.abs(k-z/2).max(), np.abs(k+1-z/2).max())
c = np.where(~inU)[0]; p = par[c]; tp = np.where(inU[p], 0, when[p]); slot = np.where(end[c] != end[p], (tp+when[c])/2, n1-np.abs(when[c]-tp)/2); Delta = 0
for f, G in lanes:
    s = (fam[c] == G) & (inU[p] if f < 0 else (fam[p] == f) & ~inU[p]); a, b = np.sort(slot[s]), np.sort(when[c][s]); x = np.r_[a, b, a+1e-7, b+1e-7]
    Delta += np.abs(np.searchsorted(a, x)-np.searchsorted(b, x)).max()
if CTRL == "": assert err <= 2*Ucount+Delta+8*delta+10
print(f"{info}: error {err}  bound {2*Ucount+Delta+8*delta+2:.0f}  M {M}..{max(Mg.values(), default=0):.0f}  delta {delta:.0f}  Delta {Delta}  moved {moved:.1f} nodes  lengths/tau {lenlo:.2f}-{lenhi:.2f}  |before y - y| {gap6:.1e}  LP {lp}  {CTRL}")
