#!/usr/bin/env python3
"""Reader B's checks for notes/proofs/exponent_down_B_31dec.md, written from that page.  sh run.sh  (numpy only)
No step of the proof rests on this program.  The end-to-end part (T) is given a tree as a parent list and nothing else.
Taken over from reader B's earlier check_half_B/check.py: maximum (Newton for the filling lemma), steinitz, signs."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, sys
from fractions import Fraction as Fr
from itertools import combinations
PART = sys.argv[1] if len(sys.argv) > 1 else 'all'

# ------------------------------------------------------------ taken over
def maximum(g, l, r, W, z=None):
    S = len(g); z = np.maximum(g*2, 1.) if z is None else z.copy()
    def F(z):
        Z = np.concatenate([[0], np.cumsum(z)]); return (W*np.log(Z[r]-Z[l])).sum()+(g*np.log(z)).sum()-z.sum()
    f = F(z)
    for it in range(200):
        c = np.concatenate([[0], np.cumsum(z)]); Z = c[r]-c[l]
        d = np.zeros(S+1); np.add.at(d, l, W/Z); np.add.at(d, r, -W/Z); grad = g/z+np.cumsum(d)[:S]-1
        if np.abs(grad).max() < 1e-11: break
        H = np.zeros((S+1, S+1)); v = W/Z**2
        np.add.at(H, (l, l), v); np.add.at(H, (r, r), v); np.add.at(H, (l, r), -v); np.add.at(H, (r, l), -v)
        H = np.cumsum(np.cumsum(H, 0), 1)[:S, :S]; H[np.diag_indices(S)] += g/z**2
        st = np.linalg.solve(H, grad); s = 1.
        while (z+s*st).min() <= 0 or F(z+s*st) < f-1e-9*abs(f):
            s /= 2
            if s < 1e-12: return z
        z = z+s*st; f = F(z)
    return z
def forward(S, hub, W):
    """solo boxes only: the total length S + sum W is known, so the maximum is found in one pass"""
    w = np.bincount(hub, W, S) if len(hub) else np.zeros(S); left = S+w.sum(); z = np.zeros(S); rate = 0.
    for i in range(S): rate += w[i]/left; z[i] = 1/(1-rate); left -= z[i]
    assert abs(left) < 1e-6*S; return z
def null(M): return np.linalg.svd(M)[2][-1]
def steinitz(V):
    k, d = V.shape
    if k <= d: return list(range(k))
    idx = list(range(k)); al = np.full(k, (k-d)/k); out = []
    while len(idx) > d:
        kk = len(idx); al = al*(kk-1-d)/(kk-d)
        while al.min() > 1e-9:
            fr = np.where(al < 1-1e-9)[0]
            if len(fr) <= d+1: al[np.argmin(al)] = 0; break
            z = null(np.vstack([V[idx][fr].T, np.ones(len(fr))]))
            with np.errstate(divide='ignore', invalid='ignore'):
                st = np.where(z > 1e-13, (1-al[fr])/z, np.where(z < -1e-13, -al[fr]/z, np.inf)).min()
            al[fr] += st*z; al = np.clip(al, 0, 1)
        j = int(np.argmin(al)); out.append(idx.pop(j)); al = np.delete(al, j)
    return idx+out[::-1]
def signs(V):
    n, d = V.shape; x = np.zeros(n); fr = []
    for k in range(n):
        fr.append(k)
        while len(fr) > d:
            z = null(V[fr].T); y = x[fr]
            with np.errstate(divide='ignore', invalid='ignore'):
                st = np.where(z > 1e-13, (1-y)/z, np.where(z < -1e-13, (-1-y)/z, np.inf)).min()
            y = y+st*z; x[fr] = y; new = [i for i in fr if abs(x[i]) < 1-1e-9]
            if len(new) == len(fr): new.remove(fr[int(np.argmax(np.abs(y)))])
            for i in fr:
                if i not in new: x[i] = np.sign(x[i])
            fr = new
    for i in fr: x[i] = 1. if x[i] >= 0 else -1.
    return x

# ------------------------------------------------------------ A. powers of n, exact
def powers(e):
    """n^e = E1 up to logs.  Slack of every comparison the page uses, over lanes (R = n^r, N = n^v)."""
    Rh = 1-2*e; lam = -e; w = -Rh; Ds = lam+2*Rh; th = Ds-w; bad = {}
    def put(k, s): bad[k] = min(bad.get(k, s), s)
    G = 48
    for i in range(G+1):
        for j in range(G+1):
            r = Rh*Fr(i, G); v = e+(1-2*e)*Fr(j, G)              # E1 <= N <= n/E1
            if v+r > 1-e: continue                               # (b): N R <= n/E1
            om = -v; d1 = r+om-w; d2 = r+th
            put('(4) R d/w -> 0, pair part', -(r+d1-w)); put('(4) R d/w -> 0, reserve part', -(r+d2-w))
            put('(4) reserve speed << 1/R', -(th+2*r)); put('(5) R omega/w -> 0', -(r+om-w)); put('(7) theta -> 0', -th); put('(7) omega << theta', th-om)
            put('B >= own speeds: theta R^ -> 0', -(th+Rh)); put('(6) X <= lam n', lam+1-(1-e))
            put('U edges: N w R <= E (0 allowed)', e-(v+w+r)); put('U edges: N d', e-(v+max(d1, d2))); put('U edges: N D*/n', e-(v+Ds)); put('U edges: N E/n', e-(v+e-1))
            put('given up: theta X', e-(th+1-e)); put('open spine edges X/h', e-(1-2*e))
    return bad
if PART in ('all', 'A'):
    for e in (Fr(6, 13), Fr(6, 13)-Fr(1, 500)):
        s = powers(e); print(f"A  E1 = n^({e}): violated: {[k for k, v in s.items() if v < 0]}; equality: {[k for k, v in s.items() if v == 0]}")

# ------------------------------------------------------------ V. the variation lemma of (6), alone
def variation(tau, w, G):
    """I(s) = int over windows [u,u+w] containing s of du/(tau(u+w)-tau(u)), on a grid of G+1 points; w a multiple of 1/G"""
    k = int(round(w*G)); q = 1/(tau[k:]-tau[:-k]); c = np.concatenate([[0], np.cumsum((q[1:]+q[:-1])/2)])/G; j = np.arange(G+1)
    return c[np.minimum(j, G-k)]-c[np.maximum(j-k, 0)]
if PART in ('all', 'A'):
    rng = np.random.default_rng(5); G = 6000; t = np.arange(G+1)/G; worst = 0; big = 0
    for w in (.1, .02, .005):
        k = int(round(w*G))
        for trial in range(400):
            f = rng.integers(0, 5)                               # shapes of the displacement Delta
            if f == 0: D = np.cumsum(rng.standard_normal(G+1)*(rng.random(G+1) < rng.choice([.001, .01, 1])))
            elif f == 1: D = np.sin(2*np.pi*t/w*rng.uniform(.2, 3)+rng.random()*6)
            elif f == 2: D = np.sign(np.sin(np.pi*t/w))*1.
            elif f == 3: D = (t > rng.random())*1.
            else: D = np.interp(t, np.sort(rng.random(9)), rng.standard_normal(9))
            v = np.abs(np.diff(D)).sum()
            if v == 0: continue
            D = D*(rng.uniform(.01, .5)*w/v) if trial % 2 else D*(rng.uniform(.5, 200)*w/v); tau = t+D
            le = tau[k:]-tau[:-k]
            if (np.diff(tau) < 0).any(): tau = np.maximum.accumulate(tau); le = tau[k:]-tau[:-k]
            if le.min() < w/2: continue                          # the lemma assumes windows keep half their length
            d = np.abs(np.diff(tau-t)).sum(); I = variation(tau, w, G); mid = np.abs(np.diff(I[k:G-k+1])).sum(); tot = np.abs(np.diff(I)).sum()
            assert mid <= 8*d/w+1e-9 and tot <= 4+8*d/w+1e-9; worst = max(worst, mid/(d/w)); big += 1
    print(f"V  variation lemma, {big} displaced clocks: middle part <= 8 d/w, all <= 4 + 8 d/w; largest middle part {worst:.2f} d/w")

# ------------------------------------------------------------ F. section on the floor: T_b, all rootings, own search
def Tb(b):
    e = [(i, i+1) for i in range(b-1)]; n = b
    for p in range(b):
        for _ in range(b): c = n; n += 1; e.append((p, c)); e += [(c, n+i) for i in range(b)]; n += b
    return n, e
def mu(n, e, root, top):
    adj = [[] for _ in range(n)]; [(adj[a].append(b), adj[b].append(a)) for a, b in e]; par = [-1]*n; o = [root]
    for v in o:
        for u in adj[v]:
            if u != par[v]: par[u] = v; o.append(u)
    best = 10**9
    for k in range(top-1):
        for U in combinations(range(n), k):
            s = [1]*n; hs = [[] for _ in range(n)]
            for v in reversed(o[1:]):
                if v not in U and par[v] not in U: s[par[v]] += s[v]; hs[par[v]].append(s[v])
            for h in range(2, top-k+1): best = min(best, k+h+max((sum(x >= h for x in hs[v]) for v in range(n) if v not in U), default=0))
    return best
if PART in ('all', 'A'):
    for b in (2, 3):
        n, e = Tb(b); reps = {'path': range(b), 'child': [b], 'leaf': [b+1]} if b == 3 else {'path': range(b), 'others': range(b, n)}
        print(f"F  T_{b} ({n} nodes): mu =", {k: sorted({mu(n, e, r, b+3) for r in v}) for k, v in reps.items()}, f"(page: {b+2} from a path node, at least {b+2} always)")

# ------------------------------------------------------------ T. a tree in, a numbering out
def heights(par, alive):
    s = [1]*len(par)
    for v in range(len(par)-1, 0, -1):
        if alive[v] and alive[par[v]]: s[par[v]] += s[v]
    return s
def analyse(par, X, h, e1):
    """cut, pieces, spines, local branches.  par[v] < v."""
    n = len(par); inU = [False]*n; s = [1]*n
    for v in range(n-1, -1, -1):
        if s[v] > X: inU[v] = True
        elif v: s[par[v]] += s[v]
    kids = [[] for _ in range(n)]
    for v in range(1, n): kids[par[v]].append(v)
    s = heights(par, [not x for x in inU]); U = [v for v in range(n) if inU[v]]; pieces = []; atU = {u: [] for u in U}; orphan = None
    def branch(v):
        """nodes of a light branch, contact first; m, nu"""
        o = [v]; sg = {v: 1}
        for x in o:
            for y in kids[x]: sg[y] = -sg[x]; o.append(y)        # a light branch holds no node of U (it would be > X below)
        return o, sum(sg.values())
    def branch_c(v):
        o = [v]; sg = {v: 1}
        for x in o:
            for y in kids[x]:
                if not inU[y]: sg[y] = -sg[x]; o.append(y)
        return o, sum(sg.values())
    for v in range(n):
        if inU[v] or (v and not inU[par[v]]): continue
        if s[v] < h:
            if v == 0: orphan = branch_c(v)
            else: atU[par[v]].append(branch_c(v))
            continue
        steps = []; hubs = []; st = [(v, 1)]
        while st:
            x, sg = st.pop(); at = len(steps); steps.append((x, sg)); K = [y for y in kids[x] if not inU[y]]
            br = sorted((y for y in K if s[y] < h), key=lambda y: -s[y]); loc = br[:e1]; rest = [branch_c(y) for y in br[e1:]]
            for y in loc:
                q = [(y, -sg)]
                while q:
                    a, sa = q.pop(); steps.append((a, sa)); q += [(b, -sa) for b in kids[a] if not inU[b]]
            if rest: hubs.append((at, sg, rest))
            st += [(y, -sg) for y in K if s[y] >= h]
        pieces.append((steps, hubs))
    if orphan and U: atU[U[0]].append(orphan)
    return U, atU, pieces, n
def even_row(R, w, M=3000):
    """section 6 of below_half_B: speeds on [0,w] and shares V"""
    r = R-1; t = np.linspace(0, w, M+1); dt = t[1]; Y = np.zeros(M+1); f = lambda s, y: 2*(.5+r*(1-s/w)+r*y)/(1-2*s)
    for i in range(M, 0, -1): k1 = f(t[i], Y[i]); Y[i-1] = Y[i]+dt*(k1+f(t[i-1], Y[i]+dt*k1))/2
    ve = .5+r*(1-t/w)+r*Y; v = .5+ve; cum = np.concatenate([[0], np.cumsum((v[1:]+v[:-1])/2*dt)]); Vw = cum[-1]; tot = 2*Vw+1-2*w
    V = lambda x: np.where(x <= w, np.interp(x, t, cum), np.where(x >= 1-w, tot-np.interp(1-x, t, cum), Vw+x-w))/tot
    return t, ve, tot, V
class Lane:
    def __init__(L, pcs, R, w, theta, solo, even=True):
        N = len(pcs); st = np.array([[len(p[0]), sum(len(h[2]) for h in p[1]), sum(len(b[0]) for h in p[1] for b in h[2]), sum(b[1] for h in p[1] for b in h[2])] for p in pcs], float)
        if not solo and even: V = st/np.maximum(np.abs(st).max(0), 1); pcs = [pcs[i] for i in steinitz(V-V.mean(0))]
        W = np.array([[p[0][0][1], sum(s for _, s in p[0]), sum(h[1]*len(h[2]) for h in p[1]), sum(h[1]*len(b[0]) for h in p[1] for b in h[2]), sum(h[1]*b[1] for h in p[1] for b in h[2])] for p in pcs], float)
        sg = signs(W/np.maximum(np.abs(W).max(0), 1)) if even else np.ones(N)
        L.node, s, L.hub, hs, L.br, L.top = [], [], [], [], [], []
        for p, o in zip(pcs, sg):
            at = len(s); L.top.append(at)
            for v, x in p[0]: L.node.append(v); s.append(x*o)
            for a, x, b in p[1]: L.hub.append(at+a); hs.append(x*o); L.br.append(b)
        L.s = np.array(s); L.S = S = len(s); L.hub = np.array(L.hub, int); L.hs = np.array(hs); L.N = N; L.solo = solo; L.w = w; L.theta = theta
        L.c = np.array([len(b) for b in L.br], float); L.m = np.array([np.mean([len(x[0]) for x in b]) for b in L.br]); L.nu = np.array([np.mean([x[1] for x in b]) for b in L.br])
        L.n = S+(L.c*L.m).sum(); L.R = L.n/S; L.rho = np.zeros(S); L.z = None; L.end = np.full(len(L.hub), S); L.beg = L.hub.copy(); L.z0 = None
        L.a = L.b = L.A = L.B = np.zeros(0, int); L.x = np.zeros(0); L.ell = L.c.copy()
        if solo or len(L.c) == 0: L.solo = True; return
        t, ve, tot, V = even_row(L.R, w); G = 200000; x = (np.arange(G)+.5)/G*(1-w); e = (np.arange(G//4)+.5)/(G//4)*w; wx = np.interp(e, t, ve)*w/(G//4)
        L.pv = np.concatenate([V(x), V(x+w), V(e), V(1-e)]); L.pu = np.concatenate([V(x+w), V(x), V(1-e), V(e)]); L.pw = np.concatenate([np.full(2*G, .5*(1-w)/G), wx, wx])/tot
        lo, hi = np.where(L.hs < 0)[0], np.where(L.hs > 0)[0]; cl, ch = L.c[lo].sum(), L.c[hi].sum(); L.cm = min(cl, ch)
        ia = np.minimum(np.searchsorted(np.cumsum(L.c[lo])/cl, L.pv), len(lo)-1); ib = np.minimum(np.searchsorted(np.cumsum(L.c[hi])/ch, L.pu), len(hi)-1)
        q = np.bincount(ia*len(hi)+ib, L.pw, len(lo)*len(hi)); k = np.where(q > 1e-9)[0]; a, b = lo[k//len(hi)], hi[k % len(hi)]; ok = L.hub[a] != L.hub[b]; a, b, k = a[ok], b[ok], k[ok]
        L.a, L.b = a, b; L.x = (1-2*theta)*L.cm*q[k]; L.A, L.B = np.minimum(L.hub[a], L.hub[b]), np.maximum(L.hub[a], L.hub[b]); L.ell = 2*theta*L.c
        L.beg = np.minimum(L.hub, L.top[max(0, N-2)])            # hubs of the last two pieces share one end box
        g = np.linspace(0, 1, 200001); L.z0 = np.diff(np.interp(np.arange(S+1)/S, V(g), g))*L.n
    def cov(L, l, r, q): return np.cumsum(np.bincount(l, q, L.S+1)-np.bincount(r, q, L.S+1))[:L.S]
    def fill(L, u, n):
        L.z = forward(L.S, L.hub, L.c*L.m) if L.solo else maximum(1+L.rho, np.r_[L.A, L.beg], np.r_[L.B, L.end], np.r_[L.x*(L.m[L.a]+L.m[L.b]), L.ell*L.m], L.z if L.z is not None else L.z0) if len(L.c) else np.ones(L.S)
        Z = np.r_[0, np.cumsum(L.z)]; L.beta = Z[-1]/(n-u); L.T = u+(n-u)*Z/Z[-1]; L.k = 2*L.x/(L.T[L.B]-L.T[L.A]); L.kr = L.ell/(n-L.T[L.beg]) if len(L.c) else L.ell
        m, v, a, b = L.m, L.nu, L.a, L.b; L.own = L.beta*(1+L.rho)/L.z; L.gm = L.cov(L.A, L.B, L.k*(m[a]-m[b])/2); L.gv = L.cov(L.A, L.B, L.k*(v[a]-v[b])/2)
        L.vp = L.cov(L.A, L.B, L.k*(v[a]+v[b])/2); L.vr = L.cov(L.beg, L.end, L.kr*v)
def plan(par, X, h, e1, small, theta, even=True, rounds=80, wfac=1.):
    U, atU, pieces, n = analyse(par, X, h, e1); u = len(U); cls = {}
    for p in pieces:
        key = tuple(int(np.log2(x))+1 if x else 0 for x in (len(p[0]), sum(len(q[2]) for q in p[1]), sum(len(b[0]) for q in p[1] for b in q[2]))); cls.setdefault(key, []).append(p)
    rest = [p for c in cls.values() if len(c) < small for p in c]; big = [c for c in cls.values() if len(c) >= small]
    Rj = [1+sum(len(b[0]) for p in c for q in p[1] for b in q[2])/sum(len(p[0]) for p in c) for c in big]; w = wfac/(8*max(Rj+[1]))
    lanes = [Lane(c, R, w, theta, False, even) for c, R in zip(big, Rj)]+([Lane(rest, 1, w, theta, True, even)] if rest else [])
    lu = [(x, b) for x in U for b in atU[x]]; cu = len(lu); mu_ = sum(len(b[0]) for _, b in lu); nu_ = sum(b[1] for _, b in lu); assert u+mu_+round(sum(L.n for L in lanes)) == n
    for k in range(rounds):
        for L in lanes: L.fill(u, n)
        y = np.unique(np.concatenate([L.T for L in lanes])); y = y[np.r_[True, np.diff(y) > 1e-10]]; y[0] = u; y[-1] = n; mid = (y[1:]+y[:-1])/2; dy = np.diff(y)
        num = 0.; B = np.full(len(mid), 1-nu_/(n-u)); sg = 0.; own = 0.
        for L in lanes: i = L.i = np.clip(np.searchsorted(L.T, mid)-1, 0, L.S-1); num = num+(L.s*L.own+L.gv)[i]; B = B-(L.vp+L.vr)[i]; sg = sg+(L.s*L.gm)[i]; own = own+L.own[i]
        d = num/(B+sg); D = np.r_[-u, -u+np.cumsum(d*dy)]; ch = 0.
        for L in lanes:
            if L.solo: continue
            DT = np.interp(L.T, y, D); q = L.x*(DT[L.B]-DT[L.A])/(L.T[L.B]-L.T[L.A]); el = L.c-np.bincount(L.a, L.x+q, len(L.c))-np.bincount(L.b, L.x-q, len(L.c)); r = np.bincount(L.i, d*L.gm[L.i]*dy, L.S)
            ch = max(ch, np.abs(el-L.ell).max(), np.abs(r-L.rho).max()); f = 1. if k < 12 else .5; L.ell = L.ell+f*(el-L.ell); L.rho = L.rho+f*(r-L.rho)
            if (L.ell <= 0).any(): return dict(bad=f"a reserve went below 0 (least left over {(L.ell/L.c).min():.3f} of the hub's contacts)", n=n, w=w, lanes=lanes)
        if ch < 1e-9: break
    return dict(n=n, u=u, U=U, lu=lu, lanes=lanes, y=y, D=D, d=d, B=B, own=own, ch=ch, it=k+1, w=w, cu=cu, small=len(rest), nU=mu_, mid=mid, dy=dy)
def laws(p, swap=False, grid=600):
    n, u, y = p['n'], p['u'], p['y']; P, Q = (y-p['D'])/2, (y+p['D'])/2; Pt, Qt = (lambda t: np.interp(t, y, P)), (lambda t: np.interp(t, y, Q)); K = np.linspace(0, n, grid)
    # slots are counted straight from the density of each stretch, on the breakpoints y
    s = np.zeros(grid); t = np.zeros(grid); PK, QK = Pt(np.maximum(K, u)), Qt(np.maximum(K, u)); given = 0.
    def solo(h, k, low):
        F, H, HK = (Pt, Qt, None) if low else (Qt, Pt, None); f = F(h)
        return k*(np.clip(K-f, H(h), H(n))-H(h)+F(n)-np.clip(n+f-K, F(h), F(n)))
    if p['cu']: k = p['cu']/(n-u); s += solo(float(u), k, True); t += k*np.maximum(K-u, 0)
    for L in p['lanes']:
        for o in range(0, len(L.a), 400):
            c = slice(o, o+400); A, B, k = (q[c][:, None] for q in (L.T[L.A], L.T[L.B], L.k)); ha, hb = L.T[L.hub[L.a[c]]][:, None], L.T[L.hub[L.b[c]]][:, None]
            t += (k*np.clip(K-A, 0, B-A)).sum(0); s += (k*(np.clip(K-Pt(ha), Qt(A), Qt(B))-Qt(A))).sum(0)
            s += (k*(np.clip(K-Qt(hb), Pt(A), Pt(B))-Pt(A))).sum(0) if not swap else (k*(np.clip(K-Pt(ha), Pt(A), Pt(B))-Pt(A))).sum(0)
        for h, b, k, o in zip(L.hub, L.beg, L.kr, L.hs):
            if h != b: given += k*(n-L.T[b]); continue
            t += k*np.maximum(K-L.T[h], 0); s += solo(L.T[h], k, o < 0)
    return np.abs(s-t).max(), t[-1], given
def number(p, par, seed=0):
    """contacts at quantiles of their law, random offset; light branches placed whole.  Every node of the given tree gets one number."""
    rng = np.random.default_rng(seed); n, u, y = p['n'], p['u'], p['y']; P, Q = (y-p['D'])/2, (y+p['D'])/2; ev = [(i-.5*u-1, 0, [(v, -1)]) for i, v in enumerate(p['U'])]
    inv = lambda F, val: np.interp(val, F, y)
    def draw(parts, br):
        w = np.array([q[2]*(np.interp(q[1], y, q[3])-np.interp(q[0], y, q[3])) for q in parts]); W = np.r_[0, np.cumsum(np.maximum(w, 0))]; pt = (np.arange(len(br))+rng.random())/len(br)*W[-1]
        for b, x, j in zip([br[i] for i in rng.permutation(len(br))], pt, np.clip(np.searchsorted(W, pt, side='right')-1, 0, len(parts)-1)):
            A, B, k, F, side = parts[j]; a = np.interp(A, y, F); T = inv(F, a+(x-W[j])/k); T = min(max(T, A), B); yield T, side, b
    def place(T, side, b):
        sg = {b[0][0]: side}; o = [(b[0][0], side)]
        for v in b[0][1:]: sg[v] = -sg[par[v]]; o.append((v, sg[v]))
        ev.append((T, 1, o))
    if p['cu']:
        for T, side, b in draw([(u, n, p['cu']/(n-u), F, e) for F, e in ((Q, 1), (P, -1))], [b for _, b in p['lu']]): place(T, side, b)
    for L in p['lanes']:
        for v, s, T in zip(L.node, L.s, L.T): ev.append((T, 0, [(v, int(s))]))
        for j in range(len(L.c)):
            parts = [(L.T[L.A[i]], L.T[L.B[i]], L.k[i], Q, 1) for i in np.where(L.a == j)[0]]+[(L.T[L.A[i]], L.T[L.B[i]], L.k[i], P, -1) for i in np.where(L.b == j)[0]]
            parts += [(L.T[L.beg[j]], n, L.kr[j], F, e) for F, e in ((Q, 1), (P, -1))]
            for T, side, b in draw(sorted(parts, key=lambda q: q[:2]), L.br[j]): place(T, side, b)
    ev.sort(key=lambda e: e[:2]); num = [None]*n; lo = hi = 0
    for _, _, o in ev:
        for v, s in o:
            assert num[v] is None
            if s > 0: hi += 1; num[v] = n-hi
            else: num[v] = lo; lo += 1
    assert sorted(num) == list(range(n)); le = np.array([abs(num[v]-num[par[v]]) for v in range(1, n)]); return int(np.abs(np.sort(le)-np.arange(1, n)).max())

def grow(rng, spec, path=1, leaves=0, mid=0):
    """a tree: a path of `path` cut nodes; for each (N, x, light, kind) N random pieces of about x spine nodes and about `light` nodes in small branches, hung at cut nodes; leaves at the cut nodes.
    Built with no regard to colour or balance; nodes are renumbered so that parents come first."""
    ch = [[] for _ in range(path)]; par = [-1]+list(range(path-1)); add = lambda p: (par.append(p), len(par)-1)[1]
    for N, x, light, kind in spec:
        for _ in range(N):
            sp = [add(int(rng.integers(path)))]
            for _ in range(int(x*rng.uniform(.8, 1.2))-1): sp.append(add(sp[-1] if rng.random() < .85 else sp[int(rng.integers(max(0, len(sp)-3), len(sp)))]))
            hubs = rng.choice(sp, 2); left = int(light*rng.uniform(.8, 1.25))
            while left > 0:
                k = 1 if kind == 'leaf' else int(rng.integers(1, 5)); at = add(int(rng.choice(hubs))); nodes = [at]; left -= k
                for _ in range(k-1): nodes.append(add(int(rng.choice(nodes))))
    for _ in range(leaves): add(int(rng.integers(path)))
    return par
def pairs_even(L, p):
    """(6): pair part of sum kappa*nu-bar against its main part (hubs spread evenly in share, real clock); returns sup of the error and the variation of the main part, both divided by the lane's speed"""
    u, n = p['u'], p['n']; st = lambda v: np.interp(v*L.S, np.arange(L.S+1), L.T); a, b = st(L.pv), st(L.pu); lo, hi = np.minimum(a, b), np.maximum(a, b); nb = (L.c*L.nu).sum()/L.c.sum()
    r = 2*(1-2*L.theta)*L.cm*L.pw*nb/(hi-lo); g = np.linspace(u, n, 1202)[1:-1]
    def upto(x): o = np.argsort(x); c = np.r_[0, np.cumsum(r[o])]; return c[np.searchsorted(x[o], g)]
    G = upto(lo)-upto(hi); real = L.vp[np.clip(np.searchsorted(L.T, g)-1, 0, L.S-1)]; return np.abs(G-real).max()/L.beta, np.abs(np.diff(G[::4])).sum()/L.beta
CASES = {
 'T1': [('one class', dict(spec=[(400, 6, 8, 'leaf')]), dict(X=60, h=8, e1=1, small=30, theta=.1)),
        ('two classes, leaves at the root', dict(spec=[(300, 8, 12, 'mix'), (500, 4, 4, 'leaf')], leaves=900), dict(X=80, h=6, e1=1, small=60, theta=.08))],
 'T2': [('three classes and four large pieces, 5 cut nodes', dict(spec=[(200, 10, 14, 'mix'), (350, 6, 6, 'leaf'), (300, 7, 0, 'leaf'), (4, 60, 90, 'mix')], path=5, leaves=600), dict(X=400, h=6, e1=1, small=60, theta=.1))],
 'T3': [('T_b with b = 12', 12, dict(X=200, h=8, e1=2, small=30, theta=.1)), ('T_b with b = 12, larger reserve', 12, dict(X=200, h=8, e1=6, small=30, theta=.25)), ('T_b with b = 16, larger reserve', 16, dict(X=400, h=10, e1=8, small=30, theta=.25))],
 'T4': (100, 200, 400, 800), 'T5': (1600,)}
def show(name, par, prm, seed, note=''):
    p = plan(par, **prm); n = len(par)
    if 'bad' in p: print(f"{name}{note}: n={n}: {p['bad']}"); return None
    law, tot, given = laws(p); L = [q for q in p['lanes'] if not q.solo]; D = p['D']; er = number(p, par, seed)
    rates = sum(q.beta for q in p['lanes'])+p['nU']/(n-p['u']); left = [((q.ell/q.c).min(), (q.ell/q.c).max()) for q in L]
    print(f"{name}{note}: n={n}, |U|={p['u']}, lanes (N, R) {[(q.N, round(float(q.R), 2)) for q in p['lanes'] if not (q.solo and p['small'] and q is p['lanes'][-1])]}, pieces in lane 0: {p['small']}, w={p['w']:.3f}; {p['it']} rounds, last change {p['ch']:.0e}; rates add to 1{rates-1:+.0e}; "
          f"P',Q'>=0: {bool(np.abs(p['d']).max() <= 1+1e-9)}; B - own speeds >= {(p['B']-p['own']).min():.3f}; left over {min(a for a, _ in left):.2f}..{max(b for _, b in left):.2f} (theta {prm['theta']}); range of D/n {(D.max()-D.min())/n:.4f}; "
          f"slots - tags {law:.0e} of {tot:.0f} contacts (control {laws(p, True)[0]:.0f}), given up {given:.1f}; numbered: error {er}, sqrt n {n**.5:.0f}", flush=True)
    assert p['ch'] < 1e-6 and law < 1e-5 and abs(rates-1) < 1e-8 and (p['B']-p['own']).min() > -1e-8 and np.abs(p['d']).max() <= 1+1e-9
    return p
for part, cases in CASES.items():
    if PART not in ('all', part): continue
    if part in ('T4', 'T5'):
        if part == 'T4': print("S  one class twice over, N growing (R about 2.3; same recipe): the sizes that (2)-(6) bound, times N where the page says 1/N")
        for N in cases:
            rng = np.random.default_rng(3); par = grow(rng, [(N, 4, 5, 'mix'), (N//2, 3, 3, 'leaf')], leaves=N); p = plan(par, X=40, h=4, e1=1, small=N//4, theta=.03, wfac=1.)
            if 'bad' in p: print(f"S  N={N}: {p['bad']}"); continue
            Ls = [q for q in p['lanes'] if not q.solo]; f = []
            for q in Ls:
                e, v = pairs_even(q, p); x = q.z/q.z0; f.append((q.N, q.R, x.min(), x.max(), np.abs(q.z-q.z0).sum()/q.n, np.abs(q.gm).max()/q.beta*q.N, np.abs(q.gv).max()/q.beta*q.N, e*q.N, v))
            D = p['D']; print(f"S  n={p['n']}, {p['it']} rounds, w={p['w']:.3f}, range of D times N/n: {(D.max()-D.min())/p['n']*N:.2f}, variation of B {np.abs(np.diff(p['B'])).sum():.2f}")
            for q in f: print("     N=%d R=%.2f: step/model step %.2f..%.2f, sum|z-z0|/n %.3f; N*|gamma m| %.1f, N*|gamma nu| %.1f; (6): N*error of B %.1f, variation of main part %.2f" % q, flush=True)
        continue
    for name, arg, prm in cases:
        for seed in ((1, 2) if isinstance(arg, dict) else (1,)):
            if isinstance(arg, dict): par = grow(np.random.default_rng(seed), **arg)
            else:
                n, e = Tb(arg); par = [-1]*n; 
                for a, b in e: par[b] = a
            show('T  '+name, par, prm, seed, f", seed {seed}" if isinstance(arg, dict) else '')
