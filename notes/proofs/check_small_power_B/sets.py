"""Reader B's own check of small_power_B_31dec.md: any tree -> sets (cutting) -> families FOUND by sorting -> plan with the clock -> numbers -> error.
Nothing is imported from the writer or from A.   python3 sets.py KIND SEED SIZE KS M L [full|lin] [flip|half]
KS = cut sizes of the layers, e.g. 1000-20; what is then left of a part is one set."""
import sys, numpy as np
from scipy.optimize import linprog
KIND, SEED, SIZE = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); KS = [int(x) for x in sys.argv[4].split("-")]; M, L = int(sys.argv[5]), int(sys.argv[6])
MODE = sys.argv[7] if len(sys.argv) > 7 else "full"; CTRL = sys.argv[8] if len(sys.argv) > 8 else ""
rng = np.random.default_rng(SEED)
def tree():
    if KIND == "path": return np.arange(-1, SIZE-1)
    if KIND == "star": return np.r_[-1, np.zeros(SIZE-1, int)]
    if KIND == "random": return np.r_[-1, (rng.random(SIZE-1)*np.arange(1, SIZE)).astype(int)]
    if KIND == "deep": i = np.arange(1, SIZE); return np.r_[-1, i-1-(rng.random(SIZE-1)*np.minimum(i, 30)).astype(int)]
    if KIND == "comb":                                                                 # a path, at each node a star of very uneven size
        k = np.where(rng.random(SIZE) < .5, 0, np.exp(rng.uniform(0, np.log(40), SIZE)).astype(int)); par = [-1]; last = 0
        for i in range(SIZE):
            if i: par.append(last); last = len(par)-1
            par += [last]*k[i]
        return np.array(par)
    if KIND == "spider":                                                               # many legs of uneven length at one node
        par = [-1]
        for l in np.exp(rng.uniform(np.log(20), np.log(400), SIZE)).astype(int): par += [0]+list(range(len(par), len(par)+l-1))
        return np.array(par)
par = tree(); n = len(par); P0 = par.tolist(); colour = [0]*n
for v in range(1, n): colour[v] = 1-colour[P0[v]]
colour = np.array(colour)

# ---- section 2: cutting. Every part contains its highest node in Q, so the root of the whole tree serves for all parts
sid = np.full(n, -1); spar = []; layer_sizes = []; bound = []
for lv in range(len(KS)+1):
    act = sid < 0
    if not act.any(): break
    top = [-1]*n; A = act.tolist(); Q = np.zeros(n, bool)
    for v in range(n):
        if A[v]: top[v] = top[P0[v]] if v and A[P0[v]] else v
    cross = act[1:] != act[par[1:]]; Q[1:][cross & act[1:]] = True; Q[par[1:][cross & ~act[1:]]] = True; q = Q.tolist()
    top = np.array(top); size = np.bincount(top[act], minlength=n); lim = (size/KS[lv] if lv < len(KS) else size*0.).tolist(); tl = top.tolist(); cnt = [0]*n; has = [0]*n; mark = [False]*n
    for v in range(n-1, -1, -1):
        if not A[v]: continue
        cnt[v] += 1; mark[v] = cnt[v] > lim[tl[v]] or q[v] or tl[v] == v or has[v] > 1
        if tl[v] != v:
            if not mark[v]: cnt[P0[v]] += cnt[v]
            has[P0[v]] += mark[v] or has[v] > 0
    mark = np.array(mark); tops = np.unique(top[act]); idof = np.full(n, -1); idof[tops] = len(spar)+np.arange(len(tops))
    if lv: assert (sid[par[tops]] >= 0).all(); spar += sid[par[tops]].tolist()
    else: spar.append(-1)
    sid[mark] = idof[top[mark]]
    if lv < len(KS): assert (np.bincount(top[mark], minlength=n)[tops] <= 2*KS[lv]+1).all()
spar = np.array(spar); m = len(spar); a, b = sid[1:], sid[par[1:]]
s0, s1 = np.bincount(sid[colour == 0], minlength=m), np.bincount(sid[colour == 1], minlength=m); ss = s0+s1; ee = np.bincount(a[a == b], minlength=m)
out = a != b; low = np.where(spar[a[out]] == b[out], a[out], b[out]); up = np.where(spar[a[out]] == b[out], b[out], a[out]); assert (spar[low] == up).all()   # every edge: inside a set or to the parent set
cc = np.bincount(low, minlength=m); assert cc[0] == 0 and set(cc[1:]) <= {1, 2}
assert (np.bincount(spar[1:], cc[1:]-1, m) == ss-1-ee).all()                          # identity (1)
height = np.zeros(m, int)
for v in range(m-1, 0, -1): height[spar[v]] = max(height[spar[v]], height[v]+1)
D = height[0]; N0 = 6*M

# ---- section 4: families of sets
fam = np.full(m, -1); V = []; nodes = []; hgt = []; inU = np.zeros(m, bool); inU[0] = True
def basis(X):
    X = X/np.sqrt((X**2).mean(0)).clip(1e-300); U, s, _ = np.linalg.svd(X, full_matrices=False); k = (s > 1e-7*s[0]).sum(); return U[:, :k]
for h in range(D):
    P = np.where((height == h) & ~inU)[0]; base = np.array([np.ones(len(P)), s0[P], s1[P], ee[P], cc[P]], float).T; cols = [base]; at = np.full(m, -1); at[P] = np.arange(len(P))
    for g in range(len(nodes)):
        c = nodes[g]; ok = at[spar[c]] >= 0
        if not ok.any(): continue
        W = V[g][ok]; q = at[spar[c[ok]]]
        for i in range(W.shape[1]):
            for j in range(i, W.shape[1]) if MODE == "full" else [0]: cols.append(np.bincount(q, W[:, i]*W[:, j], len(P))[:, None])
    X = np.hstack(cols); left = np.arange(len(P))
    while len(left) >= N0:
        F = left
        while len(F) >= N0//2:
            lev_ = (basis(X[F])**2).sum(1); bad = lev_ > L/len(left)
            if not bad.any(): break
            F = F[lev_ < np.sort(lev_[bad])[-max(1, bad.sum()//5)]]
        if len(F) < N0//2: break
        Y = X[F]; Y = Y[:, (Y != 0).any(0)]; dim = basis(Y).shape[1]; piv = []; R_ = Y/np.sqrt((Y**2).mean(0))
        while len(piv) < dim:
            nr = (R_**2).sum(0); p = int(nr.argmax()) if piv else 0; q = R_[:, p]/np.sqrt(nr[p]); R_ = R_-np.outer(q, q@R_); piv.append(p)
        fam[P[F]] = len(nodes); nodes.append(P[F]); V.append(Y[:, piv]); hgt.append(h); left = np.setdiff1d(left, F)
    inU[P[left]] = True
R = len(nodes); Zs = inU.sum()-1; u = ss[inU].sum(); n1 = n-u; S = ss.max()
if n1 == 0: sys.exit(f'{KIND} n {n}: all sets in Z, nothing to place')
mass = np.zeros(m)
for v in range(m-1, 0, -1):
    if not inU[v]: mass[spar[v]] += ss[v]+mass[v]
mu = [mass[g].mean() for g in nodes]; inner = [g for g in range(R) if mu[g] > 0]; outer = [g for g in range(R) if mu[g] == 0]
fp = np.where(inU[spar], -1, fam[spar]); lanes = {(int(fp[c]), int(fam[c])) for c in range(1, m) if not inU[c]}
Mg = {g: M*1.5**(hgt[g]-1) for g in inner}; tau = {g: 2*Mg[g]*n1/len(nodes[g]) for g in inner}
for g in sorted(inner, key=lambda g: hgt[g]):
    for (f, c) in lanes:
        if f == g and c in tau and tau[g] <= 1.01*tau[c]: Mg[g] *= 1.02*tau[c]/tau[g]; tau[g] = 2*Mg[g]*n1/len(nodes[g])
order = sorted(inner, key=lambda g: -tau[g]); lev = {g: i+1 for i, g in enumerate(order)}
for (f, c) in lanes: assert f < 0 or c in outer or lev[f] < lev[c]
info = f"{KIND} seed {SEED} n {n} cut {sys.argv[4]} sets {m} layers {D+1} largest {S} families {R} (inner {len(inner)}) lanes {len(lanes)} |U| {u} dim {max((v.shape[1] for v in V), default=0)} {MODE}"
if any(tau[g] > n1/2 for g in inner): sys.exit(info+": skip, family too small")

# ---- the plan; end = orientation (0 is +)
T = [np.array([0])]; time = np.array([0.]); w = [{}]; end = np.zeros(m, int); draft = np.zeros(m); when = np.zeros(m); grp = np.zeros(m, int); th = np.zeros(m); rank = np.array([0.])
def tm(i): return np.append(time[T[i]], n1)
def amounts(i, g):
    J = len(T[i]); c = np.where(~inU & (fp == g) & (np.arange(m) > 0))[0]; p = spar[c]; res = {}
    for G in np.unique(fam[c]):
        s = fam[c] == G; f = c[s]; j, t = (np.zeros(len(f), int), np.ones(len(f))) if g < 0 else (grp[p[s]], th[p[s]])
        A = lambda x: np.bincount(j, t*x, J)+np.bincount(np.maximum(j-1, 0), (1-t)*x, J)
        res[G] = [A(ss[f]), A(mass[f])]
    return res
def total(i): return sum((a+b for a, b in w[i].values()), np.zeros(len(T[i])))
def clock():
    global time
    l = len(T)-1; C = [None]*(l+1); C[l] = total(l); pos = [np.searchsorted(rank[T[i+1]], rank[T[i]]) for i in range(l)]
    for i in range(l-1, -1, -1): C[i] = total(i)+np.add.reduceat(C[i+1], pos[i])
    assert abs(C[0][0]-n1) < 1e-6*n1; new = time.copy()
    for i in range(l):
        b = np.append(new[T[i]], n1); k = np.repeat(np.arange(len(T[i])), np.diff(np.append(pos[i], len(T[i+1])))); c = np.r_[0, np.cumsum(C[i+1])]
        Q = np.add.reduceat(C[i+1], pos[i]); assert (Q > 0).all(); new[T[i+1]] = b[k]+(b[k+1]-b[k])*(c[:-1]-c[pos[i]][k])/Q[k]
    time = new
def vdc(i):
    x = np.zeros(len(i)); f = .5; i = i.copy()
    while i.any(): x += f*(i & 1); i >>= 1; f /= 2
    return x
def coords(g): Q = basis(V[g]); return Q*np.sqrt(len(Q))
def drafts(G):
    c_all = nodes[G]; u_all = coords(G)
    for f in sorted(set(fp[c_all])):
        s = fp[c_all] == f; c = c_all[s]; x = u_all[s]; p = spar[c]; i = 0 if f < 0 else lev[f]; J = len(T[i]); b = tm(i); key = np.lexsort(V[G][s].T)
        r_ = np.empty(len(c), int); r_[key] = np.arange(len(c)); key = r_
        if f < 0: st = np.zeros(len(c), int); last = np.ones(len(c), bool)
        else:
            o = np.lexsort((key, grp[p])); front = np.zeros(len(c), bool); E2 = [np.zeros(x.shape[1]), np.zeros(x.shape[1])]; t = th[p]
            for q in o:
                e = E2[end[p[q]]]; a1, a0 = e+(1-t[q])*x[q], e-t[q]*x[q]; front[q] = a1@a1 < a0@a0; e[:] = a1 if front[q] else a0
            st = np.maximum(grp[p]-1+front, 0); last = st == J-1
        a = end[p] if CTRL != "flip" else 1-end[p]; k = np.where(last, 2+end[p], a)
        o = np.lexsort((key, k, st)); ks = st[o]*4+k[o]; first = np.r_[True, ks[1:] != ks[:-1]]; idx = np.arange(len(o))-np.maximum.accumulate(np.where(first, np.arange(len(o)), 0)); la = last[o]
        ends = a[o].copy(); ends[la] = (idx[la]+(idx[la] >> 1)) & 1; mm = np.where(la, idx >> 1, idx); fr = (vdc(mm)+.618*(st[o] % 977)) % 1
        end[c[o]] = ends; draft[c[o]] = b[st[o]]+fr*(b[st[o]+1]-b[st[o]])
w[0] = amounts(0, -1); moved = 0.; lp = 0; lo, hi = 9, 0
for l, g in enumerate(order, 1):
    drafts(g); b = tm(l-1); k = np.maximum(1, np.floor(np.diff(b)/tau[g])).astype(int); ids = []; tn = list(time)
    for q in range(len(k)):
        ids.append(T[-1][q])
        for a in range(1, k[q]): ids.append(len(tn)); tn.append(b[q]+(b[q+1]-b[q])*a/k[q])
    time = np.array(tn); T.append(np.array(ids)); rank = time.copy(); w.append({}); t = tm(l); J = len(ids); ln = np.diff(t)/tau[g]; lo, hi = min(lo, ln.min()), max(hi, ln.max())
    v = nodes[g]; q = np.clip(np.searchsorted(t, draft[v], "right")-1, 0, J-1); j = np.where(q % 2 == end[v], q, q+1); th[v] = 1.; j[j == J] = J-1; extra = (j % 2 != end[v]); grp[v] = j
    x_ = coords(g); byg = [[] for _ in range(J)]
    for a in np.where(~extra)[0]: byg[j[a]].append(a)
    for a in range(J):
        W = x_[byg[a]]
        if a == 0: x = W.sum(0); continue
        s = W.sum(0); goal = s-x; bb = (t[a+1]-t[a])/(t[a+1]-t[a-1])
        if CTRL == "half": tt = np.full(len(W), .5)
        else:
            tt = bb+W@np.linalg.lstsq(W.T@W, goal-bb*s, rcond=1e-10)[0]
            if np.abs(tt@W-goal).max() > 1e-6*len(W) or tt.min() < 0 or tt.max() > 1:
                lp += 1; rr = linprog(np.zeros(len(W)), A_eq=W.T, b_eq=goal, bounds=(0, 1)) if len(W) else None
                if rr is None or rr.status: sys.exit(info+": no shares, groups too small")
                tt = rr.x
        th[v[byg[a]]] = tt; x = goal
    was = time[T[l]].copy()
    if CTRL == "":                                                                    # (b): new amount before t_j is 2 P of the orientation of g_(j-1)
        new = np.r_[0, np.cumsum(sum(a+b for a, b in amounts(l, g).values()))][:J]; ps = np.array([2*mass[v][(end[v] == (jj+1) % 2) & (draft[v] < t[jj])].sum() for jj in range(J)]); assert np.abs(new-ps).max() < 1e-6*n1
    w[l] = amounts(l, g)
    for i in range(l):
        if g in w[i]: w[i][g][1] = 0*w[i][g][1]
    clock(); moved = max(moved, np.abs(time[T[l]]-was).max()*len(v)/n1); assert (np.diff(tm(l)) > 0).all()
ys = np.sort(np.r_[rng.uniform(0, n1, 400), time]); am = np.zeros(len(ys))
for i in range(len(T)): am += np.interp(ys, tm(i), np.r_[0, np.cumsum(total(i))])
if CTRL == "": assert np.abs(am-ys).max() <= 1e-6*n1                                   # planned nodes before y: y
for g in outer: drafts(g); when[nodes[g]] = draft[nodes[g]]
for l, g in enumerate(order, 1): when[nodes[g]] = time[T[l]][grp[nodes[g]]]
for g in order:
    c = np.where(~inU & (fp == g))[0]; c = c[c > 0]; b = tm(lev[g]); j = grp[spar[c]]; assert (when[c] >= b[np.maximum(j-1, 0)]-1e-6).all() and (when[c] <= b[j+1]+1e-6).all()
# ---- numbers of the nodes
when[inU] = 0; draft[inU] = 0; e = end[sid] ^ colour; o = np.lexsort((sid, draft[sid], when[sid], ~inU[sid])); eo = e[o]; num = np.zeros(n, int)
num[o] = np.where(eo == 0, np.cumsum(eo == 0)-1, n-np.cumsum(eo == 1)); assert len(set(num)) == n and num.min() == 0
lens = np.sort(np.abs(num[1:]-num[par[1:]])); err = np.abs(lens-np.arange(1, n)).max()
# ---- section 6 measured
free = ~inU[sid]; pl = when[sid]; delta = 0
for a in (0, 1):
    z = np.sort(pl[free & (e == a)]); k = np.arange(len(z)); delta = max(delta, np.abs(k-z/2).max(), np.abs(k+1-z/2).max())
A_, B_ = np.arange(1, n), par[1:]; sa, sb = sid[A_], sid[B_]; child = np.where((sa == sb) | (spar[sa] == sb), sa, sb); kept = ~inU[child]; g_up = (~kept).sum(); assert g_up <= u-1+Zs
ta, tb = pl[A_[kept]], pl[B_[kept]]; opp = e[A_[kept]] != e[B_[kept]]; sl = np.sort(np.where(opp, (ta+tb)/2, n1-np.abs(ta-tb)/2)); k = np.arange(len(sl))
Slots = max(np.abs(k-sl).max(), np.abs(k+1-sl).max(), abs(len(sl)-n1)); bd = u+2*delta+2+Slots+g_up
if CTRL == "": assert err <= bd+6
print(f"{info}: error {err}  sqrt n {n**.5:.0f}  bound {bd:.0f}  M {M}..{max(Mg.values(), default=0):.0f}  delta {delta:.0f}  slots {Slots:.0f}  moved {moved:.1f} sets  LP {lp}  {CTRL}")
