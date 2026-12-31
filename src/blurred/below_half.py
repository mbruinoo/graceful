"""Checks for BELOW_HALF.md.   python3 below_half.py
1. fill lemma: for any spine and any boxes the concave function has a maximiser, and there every box is used up evenly (random boxes).
2. the row plan on rows of pieces: slots and tags of all contacts agree exactly, whatever the clumps and the lopsidedness.
3. the same plan rounded in the simplest way (tags at quantiles), as a labelling of a real tree, against the older constructions' scale sqrt(n)."""
import sys, numpy as np
rng = np.random.default_rng(5)

def fill(nb, A, B, w, rho=0., tol=1e-11, it=20000, z=None):
    """maximise sum w log(z[A..B-1]) + sum (1+rho) log z - sum z ; update z <- 1+rho+z*rate raises the function at every step"""
    z = np.ones(nb)*(1+w.sum()/nb) if z is None else z
    for k in range(it):
        Z = np.concatenate([[0], np.cumsum(z)]); r = w/(Z[B]-Z[A])
        rate = np.cumsum(np.bincount(A, r, nb+1)-np.bincount(B, r, nb+1))[:nb]
        y = 1+rho+z*rate; e = np.abs(y/z-1).max(); z = y
        if e < tol: break
    return z, k

def ideal(r, w, beta=1., G=20001):
    """the even row in time [0,1]: middle speed vm, end speed ve on [0,w]; returns t grid, V (share of the row begun), cumulative rates"""
    t = np.linspace(0, w, G); dt = t[1]; f = .5+r*(1-t/w); Y = np.zeros(G)
    for i in range(G-1, 0, -1):
        k1 = 2*(f[i]+r*Y[i])/(1-2*t[i]); y1 = Y[i]+dt*k1; Y[i-1] = Y[i]+dt/2*(k1+2*(f[i-1]+r*y1)/(1-2*t[i-1]))
    ve = f+r*Y; vm = beta/(1+r+r*Y[0]); ve *= vm
    Ce = np.concatenate([[0], np.cumsum((ve[1:]+ve[:-1])/2*dt)]); tot = 2*Ce[-1]+vm*(1-w)
    def V(x):
        x = np.asarray(x, float); m = vm*(.5*np.minimum(x, 1-w)+.5*np.maximum(x-w, 0))
        e = np.interp(np.minimum(x, w), t, Ce)+np.where(x > 1-w, Ce[-1]-np.interp(np.clip(1-x, 0, w), t, Ce), 0)
        return (m+e)/tot
    return V, vm/tot, (lambda x: np.interp(x, t, Ce)/tot)

def pairs(cl, ch, r, w):
    """weights x (share of contacts) of boxes (low hub, high hub); marginals are exactly cl/sum, ch/sum"""
    V, vm, CE = ideal(r, w); g = np.linspace(0, 1, 40001); gv = V(g); Bl = np.concatenate([[0], np.cumsum(cl)/cl.sum()]); Bh = np.concatenate([[0], np.cumsum(ch)/ch.sum()])
    inv = lambda q: np.interp(q, gv, g); out = []
    look = lambda b, x: np.clip(np.searchsorted(b, V(x), side="right")-1, 0, len(b)-2)
    for first, second, lowfirst in ((Bl, Bh, 1), (Bh, Bl, 0)):
        for shape in ("window", "nested"):
            a, b = inv(first), inv(second)
            T = np.concatenate([a, b-w if shape == "window" else 1-b]); T = np.unique(np.clip(T, 0, 1-w if shape == "window" else w)); m = (T[1:]+T[:-1])/2
            wt = vm/2*np.diff(T) if shape == "window" else np.diff(CE(T)); i = look(first, m); j = look(second, m+w if shape == "window" else 1-m)
            out.append(np.c_[i if lowfirst else j, j if lowfirst else i, wt])
    o = np.concatenate(out); return o[:, 0].astype(int), o[:, 1].astype(int), o[:, 2]

def plan(sg, hub, col, c, m, nu, w, theta=.02, rounds=60):
    """sg: +1 high / -1 low for each spine step; lumps: step, colour (0 low, 1 high), contacts, mean nodes and mean root-colour excess of a branch"""
    S = len(sg); L, H = np.where(col == 0)[0], np.where(col == 1)[0]; r = (c*m).sum()/S
    i, j, x = pairs(c[L], c[H], r, w); a, b = L[i], H[j]; C0 = min(c[L].sum(), c[H].sum())*(1-2*theta); x = x*C0
    A, B = np.minimum(hub[a], hub[b]), np.maximum(hub[a], hub[b]); ok = B > A; lost = x[~ok].sum(); a, b, x, A, B = a[ok], b[ok], x[ok], A[ok], B[ok]
    ell = c*2*theta; rho = np.zeros(S); z = None; n = S+(c*m).sum(); E = np.full(len(hub), S)
    for k in range(rounds):
        z, _ = fill(S, np.r_[A, hub], np.r_[B, E], np.r_[x*(m[a]+m[b]), ell*m], rho, 1e-12, 3000, z)
        Z = np.concatenate([[0], np.cumsum(z)]); kap = 2*x/(Z[B]-Z[A]); ks = ell/(Z[-1]-Z[hub])
        cov = lambda A, B, q: np.cumsum(np.bincount(A, q, S+1)-np.bincount(B, q, S+1))[:S]
        nb = cov(A, B, kap*(nu[a]+nu[b])/2)+cov(hub, E, ks*nu); d = (sg+z*cov(A, B, kap*(nu[a]-nu[b])/2))/(1-nb)
        D = np.concatenate([[0], np.cumsum(d)]); Q, P = (Z+D)/2, (Z-D)/2
        use = np.bincount(a, kap*(Q[B]-Q[A]), len(c))+np.bincount(b, kap*(P[B]-P[A]), len(c)); e2 = c-use; r2 = d*cov(A, B, kap*(m[a]-m[b])/2)
        ch = max(np.abs(e2-ell).max(), np.abs(r2-rho).max()); ell, rho = e2, r2
        if ch < 1e-8: break
    return dict(Z=Z, P=P, Q=Q, a=a, b=b, A=A, B=B, kap=kap, ell=ell, ks=ks, z=z, d=d, D=D, n=n, lost=lost, change=ch, rounds=k)

def laws(p, hub, col, grid=3000):
    """largest difference of slot law and tag law over all contacts of the plan"""
    Z, P, Q = p["Z"], p["P"], p["Q"]; K = np.linspace(0, Z[-1], grid); PK, QK = np.interp(K, Z, P), np.interp(K, Z, Q); s = np.zeros(grid); t = np.zeros(grid); T = Z[-1]
    for lo in range(0, len(p["a"]), 500):
        q = slice(lo, lo+500); A, B, k = p["A"][q, None], p["B"][q, None], p["kap"][q, None]; sa, sb = p["a"][q], p["b"][q]
        t += (k*(np.clip(QK, Q[A], Q[B])-Q[A]+np.clip(PK, P[A], P[B])-P[A])).sum(0)
        s += (k*(np.clip(K-P[hub[sa]][:, None], Q[A], Q[B])-Q[A]+np.clip(K-Q[hub[sb]][:, None], P[A], P[B])-P[A])).sum(0)
    for h, c, k in zip(hub, col, p["ks"]):
        U, V = (P, Q) if c == 0 else (Q, P); UK, VK = (PK, QK) if c == 0 else (QK, PK)   # hub on side U; contact on V: slot U(h)+V(y); contact on U: slot T-U(y)+U(h)
        t += k*np.maximum(K-Z[h], 0); s += k*(np.clip(K-U[h], V[h], V[-1])-V[h]+U[-1]-np.clip(T+U[h]-K, U[h], U[-1]))
    return np.abs(s-t).max(), t[-1]

def row(N, x, kind):
    """N pieces: spine walk with sides, lumps of leaves; orientation alternates in pairs (+ - - +)"""
    sg, hub, col, c, start = [], [], [], [], []
    for i in range(N):
        o = 1 if i % 4 in (0, 3) else -1; s = np.resize([1, -1], x)
        if kind == "lopsided": s = np.ones(x, int); s[::4] = -1; s[x//2:] = np.resize([1, -1], x-x//2)
        s = s*o; start.append(len(sg))
        if kind == "random": hs = rng.choice(x, 3, replace=False); cs = rng.multinomial(rng.integers(x//2, 3*x//2), rng.dirichlet([.5]*3))
        else: hs, cs = [x//3//4*4], [x]
        for h, k in zip(hs, cs):
            if k: hub.append(len(sg)+h); col.append(int(s[h] > 0)); c.append(k)
        sg += list(s)
    o = np.argsort(hub, kind="stable"); return np.array(sg), np.array(hub)[o], np.array(col)[o], np.array(c, float)[o], np.array(start)

def label(p, sg, hub, col, c, start):
    """round: every hub's contacts at quantiles of its own tag law (random offset); returns largest error of the k-th shortest edge count, hubs' contacts only and all edges"""
    Z, P, Q = p["Z"], p["P"], p["Q"]; S = len(sg); own = [[] for _ in hub]
    for a, b, A, B, k in zip(p["a"], p["b"], p["A"], p["B"], p["kap"]): own[a].append((A, B, k, 0)); own[b].append((A, B, k, 1))
    t, side, par = [np.arange(S)*0.+Z[:-1]], [(sg > 0).astype(int)], [np.full(S, -1)]
    for h in range(len(hub)):
        # pieces of the law: (from, to in the own side coordinate, side of the contact, count)
        L = [(A, B, 1-col[h], k*((Q if col[h] == 0 else P)[B]-(Q if col[h] == 0 else P)[A])) for A, B, k, _ in own[h]]
        for sd in (0, 1): F = Q if sd else P; L.append((hub[h], S, sd, p["ks"][h]*(F[-1]-F[hub[h]])))
        L.sort(); w = np.array([l[3] for l in L]); W = np.concatenate([[0], np.cumsum(w)]); k = int(c[h]); q = (np.arange(k)+rng.random())*W[-1]/k; i = np.clip(np.searchsorted(W, q, side="right")-1, 0, len(w)-1)
        f = (q-W[i])/w[i]; tt = np.empty(k); ss = np.empty(k, int)
        for u in np.unique(i): A, B, sd, _ = L[u]; F = Q if sd else P; m = i == u; tt[m] = np.interp(F[A]+f[m]*(F[B]-F[A]), F, Z); ss[m] = sd
        t.append(tt); side.append(ss); par.append(np.full(k, hub[h]))
    t, side, par = map(np.concatenate, (t, side, par)); o = np.argsort(t, kind="stable"); n = len(t)+1; num = np.empty(n-1, int); hi = side[o] == 1
    num[o] = np.where(hi, n-1-(np.cumsum(hi)-1), np.cumsum(~hi))                    # the root is number 0, on the low side
    first = np.zeros(S, bool); first[start] = 1; e_spine = np.abs(num[1:S]-num[:S-1])[~first[1:]]; e_start = num[start]; e_c = np.abs(num[S:]-num[par[S:]])
    # spine edges: consecutive nodes on one side cannot be joined, so a run hangs on the last node of the other side
    last = [None, None]; ls = []
    for i in range(S):
        if first[i]: last = [None, None]; ls.append(num[i])
        else: ls.append(abs(num[i]-num[last[1-side[i]]]) if last[1-side[i]] is not None else 0)
        last[side[i]] = i
    ln = np.concatenate([ls, e_c]).astype(int); assert (ln > 0).all() and len(ln) == n-1
    cnt = np.cumsum(np.bincount(ln, minlength=n))[1:]; return n, np.abs(cnt-np.arange(1, n)).max()

if __name__ == "__main__":
    worst = 0
    for _ in range(300):
        nb = int(rng.integers(1, 40)); k = int(rng.integers(1, 60)); A = rng.integers(0, nb, k); B = np.array([rng.integers(a+1, nb+1) for a in A]); w = rng.exponential(5, k)
        z, _ = fill(nb, A, B, w); Z = np.concatenate([[0], np.cumsum(z)]); worst = max(worst, abs(Z[-1]-nb-w.sum())/Z[-1]); assert z.min() > .999999
    print(f"1. fill lemma: 300 random spines and box families, total length = spine + branches to {worst:.1e} (relative)")
    print("2./3. N pieces of x spine nodes with clumps of leaves at one root")
    for kind in sys.argv[1:] or ("same", "random", "lopsided"):
        for N, x in ((60, 60), (200, 200), (500, 500)):
            sg, hub, col, c, st = row(N, x, kind); m = np.ones(len(c)); p = plan(sg, hub, col, c, m, m, .05); d, tot = laws(p, hub, col); n, e = label(p, sg, hub, col, c, st)
            print(f"  {kind:9s} N=x={N:4d} n={n:7d} sqrt n={n**.5:5.0f} contacts/piece {c.sum()/N:5.0f} | plan: slot law - tag law {d:.1e} (lost {p['lost']:.0f}), P-Q up to {np.abs(p['D']).max():.0f}, left over {100*p['ell'].min()/1:.0f}.. min share {(p['ell']/c).min():.3f} max {(p['ell']/c).max():.3f}, last change {p['change']:.0e} | labelling error {e}", flush=True)
