"""The numbering of every_depth_B_31dec.md, sections 4 and 5, for trees with any number of layers; written from that page.
M is chosen by hand and far smaller than the proof's; the choice lemma is replaced by a simple even rounding whose error E is measured.
Exact statements are asserted; errors are reported in units of M. family(v) is given (rounds from outside), one string per node."""
import sys, random, math, collections, time
import numpy as np
from scipy.optimize import linprog
MX = collections.defaultdict(float); ST = collections.Counter()
def mx(k, v): MX[k] = max(MX[k], float(v))
def pdev(A, B, tol=1e-7):
    """max over x of |#A<x - #B<x|, equal values treated together"""
    A = np.sort(np.round(np.asarray(A, float)/tol)); B = np.sort(np.round(np.asarray(B, float)/tol)); x = np.r_[A, B]
    return max(np.abs(np.searchsorted(A, x, s)-np.searchsorted(B, x, s)).max() for s in ('left', 'right')) if len(x) else 0
def fluid(x, a, b, w):
    """amount below x of pieces spread evenly over [a,b]"""
    o = np.zeros(len(x))
    for i in range(0, len(a), 2000): o += (w[i:i+2000]*np.clip((x[:, None]-a[i:i+2000])/np.maximum(b[i:i+2000]-a[i:i+2000], 1e-300), 0, 1)).sum(1)
    return o
class Fam: pass

def build(par, lab, M, seed=0, split_last=True, half=False, slack=1.):
    """par[v] parent (None: hub at the one node of U); lab[v]: a label; family = labels along the path. Returns (error, info)"""
    rng = random.Random(seed); N = len(par); n = N+1; ch = [[] for _ in range(N)]; pre = []; fam = {}; F = {}
    for v in range(N):                                                  # parents have smaller names
        if par[v] is not None: ch[par[v]].append(v)
        p = (lab[v],) if par[v] is None else fam[par[v]]+(lab[v],); fam[v] = p; F.setdefault(p, []).append(v)
    kids = collections.defaultdict(list)
    for p in F:
        if len(p) > 1: kids[p[:-1]].append(p)
    # vectors V, from the bottom up; mass
    ix = {}; V = {}; mass = np.ones(N)
    for v in range(N-1, -1, -1):
        if par[v] is not None: mass[par[v]] += mass[v]
    for p in sorted(F, key=len, reverse=True):
        f = F[p]; ix.update((v, i) for i, v in enumerate(f)); cols = [np.ones(len(f))]
        for g in kids[p]:
            W = V[g]; own = np.array([ix[par[c]] for c in F[g]]); r = W.shape[1]
            for a in range(r):
                for b in range(a, r): q = np.bincount(own, W[:, a]*W[:, b], len(f)); cols.append(q/q.max())
        A = np.stack(cols, 1); U, w, vt = np.linalg.svd(A, full_matrices=False); k = w > w[0]*1e-7; V[p] = U[:, k]*math.sqrt(len(f))      # coordinates u with average of u u^T = 1
        mx("largest |u|^2 (Lambda)", (V[p]**2).sum(1).max())
    info = {}; T = np.zeros(N); end = np.zeros(N, int); frac = np.zeros(N); st = np.zeros(N, int); D = {}
    # ---- drafts and groups, top down
    for p in sorted(F, key=len):
        f = np.array(F[p]); o = Fam(); D[p] = o; o.f = f; top = len(p) == 1; P = None if top else D[p[:-1]]
        lists = collections.defaultdict(list)                           # (stretch, end, parent's end or None) -> nodes
        if top: fs = list(f); fs.sort(key=lambda v: (mass[v], v)); o.S = 1; [lists[(0, i % 2, None)].append(v) for i, v in enumerate(fs)]; o.exp = [len(f)/2.]
        else:
            o.S = P.J; o.exp = [0.]*P.J; back = collections.defaultdict(list)
            for g, vs in P.groups.items():
                e = g % 2; acc = {}; allc = sorted(((mass[c], rng.random(), c, v) for v in vs for c in ch[v] if fam[c] == p)); a = rng.random(); fw = []; bk = []
                for _, _, c, v in allc:
                    a += P.th[v]
                    if a >= 1: a -= 1; fw.append(c)
                    else: bk.append(c)
                x = sum(P.th[v]*sum(fam[c] == p for c in ch[v]) for v in vs)
                if g < P.J-1: lists[(g, 1-e, None)] += fw; o.exp[g] = x
                else: back['x', e] += fw; o.exp[g] += x/2
                if g: lists[(g-1, 1-e, None)] += bk
            ex = [c for v in P.extra for c in ch[v] if fam[c] == p]; back['x', P.J % 2] += ex; o.exp[P.J-1] += len(ex)/2
            for (_, e), cs in back.items():                             # last stretch: each parent's end is halved by itself
                cs.sort(key=lambda c: (mass[c], c))
                for i, c in enumerate(cs): lists[(P.J-1, i % 2 if split_last else 1-e, e)].append(c)
        merged = collections.defaultdict(list)
        for (s, e, q), vs in lists.items():
            vs.sort(key=lambda v: (mass[v], v)); r0 = rng.random()
            for i, v in enumerate(vs): st[v] = s; end[v] = e; frac[v] = min(1-1e-9, max(1e-9, (r0+i*0.6180339887498949) % 1))
        o.dr = st[f]+frac[f]                                            # draft coordinate: stretch + fraction
        o.has = bool(kids[p])
        # E: prefix counts against the plan, each end
        ec = np.r_[0, np.cumsum(o.exp)]
        for e in (0, 1): z = np.sort(o.dr[end[f] == e]); d = np.abs(np.interp(z, np.arange(o.S+1), ec)-np.arange(1, len(z)+1)).max() if len(z) else 0; mx("E, counts only", d)
        if not o.has: continue
        t = [0.]
        for s in range(o.S):
            k = max(1, int(o.exp[s]//M)); t += [s+(i+1)/k for i in range(k)]
        o.t = np.array(t); o.J = len(t)-1; o.groups = {}; o.extra = []; o.th = {}
        if o.J < 2: raise ValueError("too few nodes for groups")
        cell = np.clip(np.searchsorted(o.t, o.dr, 'right')-1, 0, o.J-1)
        for v, c in zip(f, cell):
            j = c if c % 2 == end[v] else c+1                           # low (0) for even j, high for odd j
            if j <= o.J-1: o.groups.setdefault(j, []).append(v)
            else: o.extra.append(v)
        for j in range(o.J): o.groups.setdefault(j, [])
        u = V[p]; x = []; pos = {v: i for i, v in enumerate(f)}
        PP = lambda e, tt: u[(end[f] == e) & (o.dr < tt)].sum(0)
        for j in range(o.J):
            I = [pos[v] for v in o.groups[j]]; tot = u[I].sum(0)
            if j == 0: x.append(tot); th = np.ones(len(I))
            else:
                x.append(tot-x[-1]); r = x[-1]-tot/2; G = u[I].T@u[I]; et = u[I]@np.linalg.lstsq(G, r, rcond=None)[0]
                if half: et = 0*et
                elif np.abs(et).max() > .5 or np.abs(u[I].T@et-r).max() > 1e-6*len(I):
                    lp = linprog(np.zeros(len(I)), A_eq=u[I].T, b_eq=r, bounds=[(-.5, .5)]*len(I), method='highs')
                    if lp.status: raise ValueError("no shares: groups too small")
                    et = lp.x; ST['shares by linear program'] += 1
                else: ST['shares by the formula'] += 1; mx("largest |eta| of the formula", np.abs(et).max())
                th = np.clip(.5+et, 0, 1)
                if not half: assert np.abs(((1-th)[:, None]*u[I]).sum(0)-x[-2]).max() < 1e-5*(1+len(I))
            for i, q in zip(I, th): o.th[f[i]] = q
            e = j % 2; assert np.abs(x[j]-(PP(e, o.t[j+1])-PP(1-e, o.t[j]))).max() < 1e-6*len(f)             # (4)
            if j: assert np.abs(2*sum(x[:j])-2*PP((j-1) % 2, o.t[j])).max() < 1e-6*len(f)                      # nothing adds up
        o.x = x; one = np.linalg.lstsq(u, np.ones(len(f)), rcond=None)[0]; cx = [q@one for q in x]; o.own = [2*c for c in cx[:-1]]+[cx[-1]+len(o.extra)]; assert abs(sum(o.own)-len(f)) < 1e-6*len(f)
        for v in o.extra: o.th[v] = 1.
    # ---- lengths from the bottom up, times from the top down
    for p in sorted(F, key=len, reverse=True):
        o = D[p]
        if not o.has: continue
        o.len = np.array(o.own)
        for g in kids[p]:
            q = D[g]
            if q.has:
                s = np.clip(np.floor((q.t[:-1]+q.t[1:])/2).astype(int), 0, o.J-1); o.len = o.len+np.bincount(s, q.len, o.J)
            else: o.len = o.len+2*np.array(q.exp)
    Tm = {}
    for p in sorted(F, key=len):
        o = D[p]; bt = np.array([0., N]) if len(p) == 1 else D[p[:-1]].tau                                     # borders of the parents' stretches in time
        if not o.has: T[o.f] = bt[st[o.f]]+(bt[st[o.f]+1]-bt[st[o.f]])*frac[o.f]; continue
        s = np.clip(np.floor((o.t[:-1]+o.t[1:])/2).astype(int), 0, o.S-1); L = np.bincount(s, o.len, o.S); tau = [0.]
        for j in range(o.J): tau.append(bt[s[j]] + (tau[-1]-bt[s[j]] if tau[-1] > bt[s[j]] else 0) + o.len[j]/L[s[j]]*(bt[s[j]+1]-bt[s[j]]))
        o.tau = np.array(tau); assert abs(tau[-1]-N) < 1e-5*N
        for q in range(o.S): i = np.argmin(np.abs(o.t-q)); o.tau[i] = bt[q]                                     # exact borders
        o.tau[-1] = N
        for j, vs in o.groups.items(): T[vs] = o.tau[j]
        T[o.extra] = o.tau[o.J-1]
        ec = np.r_[0, np.cumsum(o.exp)]; mx("(6): moment against even spread, nodes / M", np.abs(np.interp(o.t, np.arange(o.S+1), ec)-np.interp(o.tau, bt, ec)).max()/M)
    # (5): the plan's amount before y is y
    A = []; B = []; W = []
    for p, o in D.items():
        bt = o.tau if o.has else (np.array([0., N]) if len(p) == 1 else D[p[:-1]].tau); w = o.own if o.has else 2*np.array(o.exp); A += list(bt[:-1]); B += list(bt[1:]); W += list(w)
    A, B, W = map(np.array, (A, B, W)); y = np.linspace(0, N, 301); mx("(5): |plan before y - y| / n", np.abs(fluid(y, A, B, W)-y).max()/n); assert MX["(5): |plan before y - y| / n"] < 1e-6
    # kid edges
    Delta = 0
    for p, o in D.items():
        f = o.f; tg = T[f]
        if len(p) == 1: ps = np.zeros(len(f)); pe = np.zeros(len(f), int)
        else: pr = np.array([par[v] for v in f]); ps = T[pr]; pe = end[pr]
        sl = np.where(pe != end[f], (ps+tg)/2, N-np.abs(tg-ps)/2); d = pdev(tg, sl); Delta += d; mx("slots against tags, one family / M", d/M)
        if len(p) > 1: assert (tg >= -1e-9).all()
    order = np.lexsort((np.arange(N), T)); cnt = [0, 0]; num = np.zeros(N, int); worst = 0
    for v in order:
        worst = max(worst, abs(cnt[0]-T[v]/2), abs(cnt[1]-T[v]/2)); num[v] = 1+cnt[0] if end[v] == 0 else n-1-cnt[1]; cnt[end[v]] += 1
    assert sorted(num) == list(range(1, n)); mx("numbers used per end against plan / M", worst/M)
    pn = np.array([0 if q is None else num[q] for q in par]); ln = np.sort(np.abs(num-pn)); err = int(np.abs(ln-np.arange(1, n)).max()); bound = 2+Delta+8*worst+10
    assert err <= bound; mx("error / bound with measured parts", err/bound); mx("error / M", err/M)
    return err, dict(n=n, families=len(F), layers=max(map(len, F)), bound=int(bound), delta=round(worst), Delta=int(Delta))

def tree(ranges, hubs, rng, kinds=1, corr=True):
    """ranges: children per node, layer by layer, (lo,hi); kinds=2: two kinds of nodes, the second with a third of the children, labelled apart; some nodes without children"""
    par = [None]*hubs; lab = [i % kinds for i in range(hubs)]; lay = list(range(hubs)); sc = {v: rng.random() for v in lay}
    for lo, hi in ranges:
        nx = []
        for v in lay:
            k = lo+(hi-lo)*(sc[v] if corr else rng.random()); k = int(k+rng.random()); k = k if not lab[v] else k//3
            for _ in range(k): par.append(v); c = len(par)-1; lab.append(int(kinds == 2 and rng.random() < .4)); nx.append(c); sc[c] = min(1, max(0, .5*sc[v]+.5*rng.random())) if corr else rng.random()
        lay = nx
    return par, lab
if __name__ == "__main__":
    part = int(sys.argv[1]); lim = float(sys.argv[2]); R = random.Random(part); t0 = time.time(); i = part
    J = [([(4, 8), (4, 8)], 400, 1), ([(3, 6), (3, 6), (3, 6)], 300, 1), ([(2, 4)]*4, 300, 1), ([(4, 8), (4, 8)], 600, 2), ([(20, 200), (1, 4)], 300, 1), ([(3, 6), (10, 60)], 500, 1), ([(3, 5), (3, 5), (3, 6)], 500, 2), ([(100, 1000)], 300, 1)]
    while time.time()-t0 < lim:
        rg, hubs, kd = J[i % 8]; i += 1; par, lab = tree(rg, hubs, R, kd); M = R.choice([15, 25, 40])
        try: e, q = build(par, lab, M, seed=i)
        except ValueError as x: ST[str(x)] += 1; continue
        ST['trees'] += 1; print(f"children {str(rg):32s} n {q['n']:7d} layers {q['layers']} families {q['families']:2d} M {M:2d} error {e:4d}  delta {q['delta']:4d} Delta {q['Delta']:4d} bound {q['bound']}", flush=True)
    print(dict(ST)); print({k: float(f"{v:.3g}") for k, v in MX.items()})
