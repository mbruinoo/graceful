"""Reader B's program for the even-branches proof, written from even_branches_B_31dec.md only.
build(parent, h) makes the plan and the numbering; check() tests every inequality of the proof with the
MEASURED rounding error put in place of E (at testable sizes the proof's E is larger than the tree)."""
import math, random
import numpy as np
EPS = 1e-7

def tree_data(par, h, largest_first=False):
    n = len(par); kids = [[] for _ in range(n)]
    for v in range(1, n): kids[par[v]].append(v)
    order = [0]
    for v in order: order += kids[v]
    size = [1]*n
    for v in reversed(order[1:]): size[par[v]] += size[v]
    spine = []; stack = [0]
    while stack:                                   # depth first, smallest spine child first
        v = stack.pop(); spine.append(v)
        ch = sorted((c for c in kids[v] if size[c] >= h), key=lambda c: size[c], reverse=not largest_first)
        stack += ch
    depth = [0]*n
    for v in order[1:]: depth[v] = depth[par[v]] + 1
    branches = []                                  # (spine index, nodes parent-first, a = contact colour count)
    for i, v in enumerate(spine):
        for c in kids[v]:
            if size[c] < h:
                nodes = [c]
                for w in nodes: nodes += kids[w]
                a = sum((depth[w]-depth[c]) % 2 == 0 for w in nodes)
                branches.append((i, nodes, a))
    d = max(sum(size[c] >= h for c in kids[v]) for v in range(n))
    return n, kids, size, spine, depth, branches, d

def build(par, h, choose='random', rng=None, pi_half=False, spine_full_speed=False, largest_first=False):
    rng = rng or random.Random(1)
    n, kids, size, spine, depth, branches, d = tree_data(par, h, largest_first)
    S = len(spine)
    m = [0]*S; ell = [0]*S
    for i, nodes, a in branches: m[i] += len(nodes); ell[i] += 1
    N = [0]*(S+1)
    for i in range(S-1, -1, -1): N[i] = N[i+1] + 1 + m[i]
    s = [0.0]*S
    for i in range(S-1): s[i+1] = n - (n - s[i])*N[i+1]/(N[i+1]+1)
    low = [depth[v] % 2 == 0 for v in spine]
    # piecewise constant speeds on [s_i, s_{i+1})
    br_at = [[] for _ in range(S)]
    for b in branches: br_at[b[0]].append(b)
    ts = s + [float(n)]; A = B = rho = 0.0
    pi = []; sig = []; rhos = []; Aab = []
    for i in range(S):
        for _, nodes, a in br_at[i]:
            A += a/(n-s[i]); B += (len(nodes)-a)/(n-s[i])
        rho += m[i]/(n-s[i]); sg = 1.0 if spine_full_speed else 1-rho
        p = ((sg if low[i] else 0)+B)/(sg+2*B) if sg+2*B > 0 else .5
        if pi_half: p = .5
        pi.append(p); sig.append(sg); rhos.append(rho); Aab.append((A, B))
    knots = np.array(ts)
    def cum(sl): return np.concatenate([[0], np.cumsum(np.array(sl)*np.diff(knots))])
    fP = cum(pi); fQ = cum([1-p for p in pi]); fW = cum(sig); fL = cum(rhos)
    fLlow = cum([pi[i]*Aab[i][0] + (1-pi[i])*Aab[i][1] for i in range(S)])
    at = lambda f, y: float(np.interp(y, knots, f))
    P = lambda y: at(fP, y); Q = lambda y: at(fQ, y)
    def lam(i, col, y):                             # planned length of a contact edge
        Ps, Qs = P(s[i]), Q(s[i])
        if low[i]: return P(y)-Ps if col else n-Ps-Q(y)
        return Q(y)-Qs if not col else n-Qs-P(y)
    # options (cell, colour) with their weights; colour True = contact goes low
    opts = []
    for i, nodes, a in branches:
        o = []
        for c in range(int(math.floor(s[i]+EPS)), n):
            lo, hi = max(c, s[i]), c+1
            wl = wh = 0.0
            for j in range(i, S):
                l = min(hi, ts[j+1]) - max(lo, ts[j])
                if l > 0: wl += l*pi[j]; wh += l*(1-pi[j])
            for col, w in ((True, wl), (False, wh)):
                if w/(n-s[i]) > 1e-12: o.append((c, col, w/(n-s[i])))
        opts.append(o)
    if choose == 'first': pick = [o[0] for o in opts]
    elif choose == 'last': pick = [o[-1] for o in opts]
    elif choose == 'random': pick = [rng.choices(o, weights=[x[2] for x in o])[0] for o in opts]
    else:                                           # ('round', threshold): the rounding lemma
        cols = [[column(n, h, b, i_c, lam(b[0], i_c[1], max(i_c[0], s[b[0]]))) for i_c in o] for b, o in zip(branches, opts)]
        idx = rounding(cols, [[x[2] for x in o] for o in opts], choose[1])
        pick = [o[k] for o, k in zip(opts, idx)]
    items = [(s[i], 0, i, None) for i in range(S)]
    for k, (b, (c, col, w)) in enumerate(zip(branches, pick)):
        items.append((max(c, s[b[0]]), 1, k, col))
    items.sort(key=lambda x: (x[0], x[1], x[2]))
    num = [None]*n; time = [None]*n; lowbef = [None]*n; lo = 0; hi = 0
    def put(v, isLow):
        nonlocal lo, hi
        time[v] = lo+hi; lowbef[v] = lo
        if isLow: num[v] = lo; lo += 1
        else: num[v] = n-1-hi; hi += 1
    for tau, kind, k, col in items:
        if kind == 0: put(spine[k], low[k])
        else:
            i, nodes, a = branches[k]
            for w in nodes: put(w, col if (depth[w]-depth[nodes[0]]) % 2 == 0 else not col)
    return dict(n=n, h=h, d=d, par=par, S=S, spine=spine, s=s, m=m, ell=ell, low=low, branches=branches, pick=pick,
                num=num, time=time, lowbef=lowbef, P=P, Q=Q, W=lambda y: at(fW, y), L=lambda y: at(fL, y),
                Ll=lambda y: at(fLlow, y), lam=lam, items=items, rhos=rhos, pi=pi)

def column(n, h, branch, opt, lam):
    """the four dyadic point masses of one option"""
    i, nodes, a = branch; c, col, _ = opt
    M = n.bit_length()
    lowc = a if col else len(nodes)-a
    lc = min(max(int(math.floor(lam+1e-9)), 0), n)
    out = {}
    for meas, pos, mass in ((0, c, len(nodes)/h), (1, c, lowc/h), (2, c, 1.0), (3, lc, 1.0)):
        for lev in range(M+1):
            if mass: out[(meas, lev, pos >> lev)] = mass
    return out

def rounding(cols, weights, thr):
    """move fractional choices along null directions; a row is held while the floating mass on it exceeds thr"""
    x = [np.array(w)/sum(w) for w in weights]
    load = {}
    for c in cols:
        for col in c:
            for r, v in col.items(): load[r] = load.get(r, 0)+v
    def floating(i): return [k for k in range(len(x[i])) if 1e-10 < x[i][k] < 1-1e-10]
    fl = {i: floating(i) for i in range(len(x))}
    fl = {i: f for i, f in fl.items() if f}
    for i in range(len(x)):
        for k in range(len(x[i])):
            if i not in fl or k not in fl[i]:
                for r, v in cols[i][k].items(): load[r] -= v
    while fl:
        var = []; rows = set(); nit = 0
        for i in fl:                                # just enough items for a null direction
            nit += 1
            for k in fl[i]:
                var.append((i, k)); rows.update(r for r in cols[i][k] if load[r] > thr+1e-9)
            if len(var) > nit+len(rows): break
        assert len(var) > nit+len(rows), "no null direction: threshold too small for the lemma"
        items = sorted({i for i, k in var}); rows = sorted(rows)
        Mx = np.zeros((len(items)+len(rows), len(var)))
        ri = {r: len(items)+j for j, r in enumerate(rows)}; ii = {i: j for j, i in enumerate(items)}
        for j, (i, k) in enumerate(var):
            Mx[ii[i], j] = 1
            for r, v in cols[i][k].items():
                if r in ri: Mx[ri[r], j] = v
        z = np.linalg.svd(Mx)[2][-1]
        assert np.abs(Mx @ z).max() < 1e-7
        step = min(((1-x[i][k])/z[j] if z[j] > 0 else x[i][k]/-z[j]) for j, (i, k) in enumerate(var) if abs(z[j]) > 1e-12)
        for j, (i, k) in enumerate(var): x[i][k] += step*z[j]
        for i in items:
            old = fl[i]; new = []
            for k in old:
                if 1e-10 < x[i][k] < 1-1e-10: new.append(k)
                else:
                    x[i][k] = round(float(x[i][k]))
                    for r, v in cols[i][k].items(): load[r] -= v
            if new: fl[i] = new
            else: del fl[i]
    for v in x: assert abs(v.sum()-1) < 1e-6
    return [int(np.argmax(v)) for v in x]

def check(R, even=True):
    """returns (names of failed statements, measured E, largest |e(t)|)"""
    n, h, d, S = R['n'], R['h'], R['d'], R['S']; par = R['par']; s = R['s']; br = R['branches']; pick = R['pick']
    P, Q, W, L, Ll, lam = R['P'], R['Q'], R['W'], R['L'], R['Ll'], R['lam']
    bad = set()
    def need(c, name):
        if not c: bad.add(name)
    need(sorted(R['num']) == list(range(n)), 'bijection')
    for i in range(S):
        N = sum(1+R['m'][j] for j in range(i, S)); need(n-s[i] >= N-EPS, 'times')
    need(max(R['rhos']) <= 1+EPS, 'rho')
    for y in range(n+1):
        need(abs(W(y)+L(y)-y) < 1e-6, 'fit'); need(abs(P(y)+Q(y)-y) < 1e-6, 'P+Q')
    # P = low walked spine + low light
    Wl = lambda y: sum(max(0, min(1, W(y)-i)) for i in range(S) if R['low'][i])
    for y in range(n+1): need(abs(Wl(y)+Ll(y)-P(y)) < 1e-6, 'low speed')
    # fluid counts and evenness
    def Gam(y): return sum(R['ell'][i]*max(0, min(y, n)-s[i])/(n-s[i]) for i in range(S))
    def Lam(u): return sum(R['ell'][i]*max(0, min(u/(n-s[i]), 1)) for i in range(S))
    for i in range(S):                       # evenness, from P and Q by exact inversion on a fine grid
        if not even or not R["ell"][i] or i % max(1, S//4): continue
        ys = np.linspace(s[i], n, 801); mid = (ys[1:]+ys[:-1])/2; w = np.diff(ys)/(n-s[i])
        pl = np.array([(P(b)-P(a))/(b-a) for a, b in zip(ys[:-1], ys[1:])])
        l1 = np.array([lam(i, True, y) for y in mid]); l2 = np.array([lam(i, False, y) for y in mid])
        for u in np.linspace(0, n-s[i], 9):
            F = (w*pl*(l1 <= u)).sum() + (w*(1-pl)*(l2 <= u)).sum()
            need(abs(F-u/(n-s[i])) < .01, 'evenness')
    # measured rounding error over prefixes
    tag = [c for c, col, _ in pick]
    lstar = [lam(b[0], col, max(c, s[b[0]])) for b, (c, col, _) in zip(br, pick)]
    mass = [len(b[1]) for b in br]; lowm = [b[2] if col else len(b[1])-b[2] for b, (c, col, _) in zip(br, pick)]
    Em = 0.0; El = 0.0
    for u in range(n+2):
        Em = max(Em, abs(sum(mw for mw, c in zip(mass, tag) if c < u)-L(min(u, n)))/h,
                     abs(sum(mw for mw, c in zip(lowm, tag) if c < u)-Ll(min(u, n)))/h,
                     abs(sum(1 for c in tag if c < u)-Gam(u)))
        El = max(El, abs(sum(1 for x in lstar if math.floor(x+1e-9) < u)-Lam(u)))
    E = max(Em, El-1, 0)
    delta = h*E+2
    time, num, lowbef = R['time'], R['num'], R['lowbef']
    spine_i = {v: i for i, v in enumerate(R['spine'])}
    for tau, kind, k, col in R['items']:
        for v in ([R['spine'][k]] if kind == 0 else br[k][1]):
            need(abs(time[v]-tau) <= delta+EPS, 'time within delta')
            need(abs(lowbef[v]-P(tau)) <= delta+EPS, 'low within delta')
            need(abs(time[v]-lowbef[v]-Q(tau)) <= 2*delta+EPS, 'high within 2delta')
    contacts = {}
    for b, (c, col, _), ls in zip(br, pick, lstar):
        v = R['spine'][b[0]]; w = b[1][0]; contacts[w] = True
        need(abs(abs(num[v]-num[w])-ls) <= 4*delta+1+EPS, 'contact length')
        need(time[w] > time[v], 'order')
    D = d*math.log(2*n/h)/math.log(d+1) if d else 0
    need(D <= d*math.log2(n)+EPS, 'D<=dlog')
    bytime = sorted(range(n), key=lambda v: time[v])
    lens = [abs(num[v]-num[par[v]]) if v else None for v in range(n)]
    worst = 0
    for t in range(n):
        K = n-1-t
        Nt = sum(1 for v in range(1, n) if lens[v] > t); e = Nt-K
        worst = max(worst, abs(e))
        O = sum(1 for v in range(1, n) if v not in contacts and time[par[v]] < K < time[v] and lens[v] > t)
        X = sum(1 for w in contacts if lens[w] > t); CK = sum(1 for w in contacts if time[w] <= K)
        need(e == O+X-CK, 'identity')
        Os = sum(1 for v in R['spine'][1:] if time[par[v]] < K < time[v])
        need(Os <= D+EPS, 'open spine edges')
        need(sum(1 for v in range(1, n) if v not in spine_i and v not in contacts and time[par[v]] < K < time[v]) <= max(h-2, 0), 'open branch edges')
        for v in range(1, n):
            if v in contacts: continue
            if time[v] <= K: need(lens[v] > t, 'closed longer')
            if time[par[v]] >= K: need(lens[v] <= t, 'late shorter')
        need(abs(X-(len(br)-Lam(t))) <= E+4*delta+3+EPS, 'X')
        need(abs(CK-Gam(K)) <= E+delta+1+EPS, 'C_K')
        need(-EPS <= Gam(K+1)-Gam(K) <= 1+EPS and abs(Gam(K+1)-(len(br)-Lam(t))) < 1e-6, 'Phi=Gamma(K+1)')
        need(-(2*E+5*delta+4)-EPS <= e <= D+h+2*E+5*delta+3+EPS, 'final')
    return bad, E, worst
