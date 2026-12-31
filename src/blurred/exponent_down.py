"""Checks for EXPONENT_DOWN.md.   python3 exponent_down.py   (about two minutes)
1. exponents: every inequality used, in powers of n, over all lanes (size m = n^mu, number N = n^nu), with exact fractions.
2. the two sup-norm lemmas on lanes with a short spine (R large): longest step / R, and window boxes / w; first inside the range of the proof (N >> R^4), then outside it.
3. classes run side by side with one common P, Q: slots and tags of all contacts agree, size of D; controls; the same trees really numbered."""
from fractions import Fraction as F
import numpy as np
from below_half import fill, pairs, ideal
def exponents(e, grid=60):
    """returns the smallest slack (in powers of n) of each inequality; positive = holds for large n"""
    g = 1-2*e; X = 1-e; lam = -e; w = -g; bad = {}
    lanes = [(e+(X-e)*F(i, grid), e+(X-e)*F(j, grid)) for i in range(grid+1) for j in range(grid+1)]; lanes = [(mu, nu) for mu, nu in lanes if mu+nu <= 1]
    D = lam+g-w                                                      # imbalance of ends: one piece / n, times 1/B <= R, times the variation of 1/B
    def put(k, s): bad[k] = min(bad.get(k, s), s)
    for mu, nu in lanes:
        R = mu-e; th = D-w
        put("R w <= 1/8 (equality allowed)", -(R+w)); put("lam R^2 < w^2", 2*w-lam-2*R); put("theta R^2 < w", w-th-2*R)
        put("lam R / w < 1", w-lam-R); put("theta R N < E", e-th-R-nu); put("N R w <= E (equality allowed)", e-nu-R-w); put("N D* < E", e-nu-D); put("theta lam n < E", e-th-lam-1); put("spine edges m/h <= E", e-(mu-e))
    return bad
def lane(N, x, R, w, rnd):
    """N pieces of x steps, light mass (R-1)x per piece in clumps, alternating orientation; returns max z / R and window box lengths / w (z = longest step)"""
    hub, col, c = [], [], []
    for i in range(N):
        a = np.sort(rnd.choice(x, 2, replace=False)); q = rnd.dirichlet([1, 1])*(R-1)*x*rnd.uniform(.5, 1.5); o = (i % 4) in (0, 3)
        for h, k, s in zip(a, q, (0, 1) if rnd.random() < .5 else (0, 0)): hub.append(i*x+h); col.append(int(s ^ o)); c.append(k)
    hub, col, c = map(np.array, (hub, col, c)); L, H = np.where(col == 0)[0], np.where(col == 1)[0]; S = N*x; r = c.sum()/S
    i, j, v = pairs(c[L], c[H], r, w); a, b = L[i], H[j]; A, B = np.minimum(hub[a], hub[b]), np.maximum(hub[a], hub[b]); ok = B > A; v = v*c.sum(); A, B, v = A[ok], B[ok], v[ok]
    z, k = fill(S, A, B, v, 0., 1e-7, 6000); Z = np.concatenate([[0], np.cumsum(z)]); le = (Z[B]-Z[A])/Z[-1]; win = le < .5
    return z.max()/(1+r), le[win].min()/w, le[win].max()/w, k

class Lane:
    """steps with colour s (+1 high), hubs (step, colour 0 low / 1 high, contacts c, mean size m, mean excess nu); solo=True: every contact in a box to the end"""
    def __init__(L, s, hub, col, c, m, nu, w, solo=False, theta=.1):
        L.s, L.hub, L.col, L.c, L.m, L.nu, L.S, L.z = np.array(s, float), np.array(hub), np.array(col), np.array(c, float), np.array(m, float), np.array(nu, float), len(s), None
        L.n = L.S+(L.c*L.m).sum(); L.solo = solo; L.rho = np.zeros(L.S); L.a = L.b = L.A = L.B = np.zeros(0, int); L.x = np.zeros(0); L.ell = L.c.copy()
        if solo: return
        lo, hi = np.where(L.col == 0)[0], np.where(L.col == 1)[0]; i, j, x = pairs(L.c[lo], L.c[hi], (L.c*L.m).sum()/L.S, w); a, b = lo[i], hi[j]
        A, B = np.minimum(L.hub[a], L.hub[b]), np.maximum(L.hub[a], L.hub[b]); ok = B > A; L.a, L.b, L.A, L.B = a[ok], b[ok], A[ok], B[ok]
        L.x = x[ok]*(1-2*theta)*min(L.c[lo].sum(), L.c[hi].sum()); L.ell = 2*theta*L.c
    def cov(L, A, B, q): return np.cumsum(np.bincount(A, q, L.S+1)-np.bincount(B, q, L.S+1))[:L.S]
    def times(L, u, n):
        E = np.full(len(L.hub), L.S); L.z, _ = fill(L.S, np.r_[L.A, L.hub], np.r_[L.B, E], np.r_[L.x*(L.m[L.a]+L.m[L.b]), L.ell*L.m], L.rho, 1e-12, 4000, L.z)
        Z = np.concatenate([[0], np.cumsum(L.z)]); L.beta = Z[-1]/(n-u); L.T = u+(n-u)*Z/Z[-1]; L.kap = 2*L.x/(L.T[L.B]-L.T[L.A]); L.ks = L.ell/(n-L.T[L.hub]); m, v, a, b = L.m, L.nu, L.a, L.b
        L.own = L.beta*(1+L.rho)/L.z; L.gm = L.cov(L.A, L.B, L.kap*(m[a]-m[b])/2); L.gv = L.cov(L.A, L.B, L.kap*(v[a]-v[b])/2); L.vb = L.cov(L.A, L.B, L.kap*(v[a]+v[b])/2)+L.cov(L.hub, E, L.ks*v)
def together(lanes, cu, rounds=80):
    """root = number 0 with cu leaves in one box; all lanes from time 1 to n; returns P, Q on breakpoints and the last change"""
    n = 1+cu+sum(L.n for L in lanes)
    for k in range(rounds):
        for L in lanes: L.times(1., n)
        y = np.unique(np.concatenate([L.T for L in lanes])); mid = (y[1:]+y[:-1])/2; num, den = 0., 1-cu/(n-1)
        for L in lanes: i = np.clip(np.searchsorted(L.T, mid)-1, 0, L.S-1); num = num+(L.s*L.own+L.gv)[i]; den = den+(L.s*L.gm-L.vb)[i]
        d = num/den; D = np.concatenate([[-1], -1+np.cumsum(d*np.diff(y))]); ch = 0
        for L in lanes:
            if L.solo: continue
            DT = np.interp(L.T, y, D); dq = L.x*(DT[L.B]-DT[L.A])/(L.T[L.B]-L.T[L.A]); e = L.c-np.bincount(L.a, L.x+dq, len(L.c))-np.bincount(L.b, L.x-dq, len(L.c)); r = L.gm*np.diff(DT)
            ch = max(ch, np.abs(e-L.ell).max(), np.abs(r-L.rho).max()); L.ell, L.rho = (L.ell+e)/2, (L.rho+r)/2                  # damped: the proof gives a fixed point, not that plain iteration finds it
        if ch < 1e-8: break
    return n, y, (y-D)/2, (y+D)/2, D, d, ch, k
def laws(lanes, cu, n, y, P, Q, swap=False, grid=1500):
    """largest |slots < K - tags < K| over all contacts; swap=True: control, contacts of high hubs spread in Q instead of P"""
    K = np.linspace(1, n, grid); p, q = (lambda t: np.interp(t, y, P)), (lambda t: np.interp(t, y, Q)); s, t = np.zeros(grid), np.zeros(grid); PK, QK = p(K), q(K)
    def solo(U, V, UK, VK, k, h): return k*(np.clip(K-U(h), V(h), V(n))-V(h)+U(n)-np.clip(n+U(h)-K, U(h), U(n)))
    k = cu/(n-1); t += k*(K-1); s += solo(p, q, PK, QK, k, 1.)
    for L in lanes:
        for lo in range(0, len(L.a), 400):
            c = slice(lo, lo+400); A, B, kap = L.T[L.A[c]][:, None], L.T[L.B[c]][:, None], L.kap[c][:, None]; ha, hb = L.T[L.hub[L.a[c]]][:, None], L.T[L.hub[L.b[c]]][:, None]
            t += (kap*(np.clip(QK, q(A), q(B))-q(A)+(np.clip(PK, p(A), p(B))-p(A)))).sum(0)
            s += (kap*(np.clip(K-p(ha), q(A), q(B))-q(A)+(np.clip(K-q(hb), p(A), p(B))-p(A) if not swap else (np.clip(K, A, B)-A)*(p(B)-p(A))/(B-A)))).sum(0)
        for h, c, k in zip(L.T[L.hub], L.col, L.ks): t += k*np.maximum(K-h, 0); s += solo(p, q, PK, QK, k, h) if c == 0 else solo(q, p, QK, PK, k, h)
    return np.abs(s-t).max(), t[-1]
def pieces(N, x, light, rnd, w, solo=False):
    """N pieces of x steps, two or three clumps of light branches (leaves, or stars of 3: size 3, excess -1), orientation + - - +"""
    s, hub, col, c, m, v = [], [], [], [], [], []
    for i in range(N):
        o = 1 if i % 4 in (0, 3) else -1; t = np.where(rnd.random(x) < .7, 1, -1)*o; at = np.sort(rnd.choice(x, 3, replace=False)); q = rnd.multinomial(int(light*rnd.uniform(.7, 1.3)), rnd.dirichlet([1]*3))
        for h, k in zip(at, q):
            if k: z = rnd.random() < .4; hub.append(i*x+h); col.append(int(t[h] > 0)); c.append(k); m.append(3 if z else 1); v.append(-1 if z else 1)
        s += list(t)
    L = Lane(s, hub, col, c, m, v, w, solo); L.piece = np.arange(N*x)//x; return L
def label(lanes, cu, n, y, P, Q, rnd):
    """a real tree and its numbering: contacts at quantiles of their law, light branches placed whole. Returns the error (k-th shortest edge against k), and numbers and edges.
    Spine step: hangs on the last step of its piece with the other colour, or on the root"""
    p, q = (lambda t: np.interp(t, y, P)), (lambda t: np.interp(t, y, Q)); items = []                 # (time, order, end, parent item, extra nodes at the other end)
    def draw(parts, k):
        W = np.concatenate([[0], np.cumsum([a[3] for a in parts])]); u = (np.arange(k)+rnd.random())*W[-1]/k; j = np.clip(np.searchsorted(W, u, side="right")-1, 0, len(parts)-1); g = np.linspace(1, n, 200001)
        for v in np.unique(j): A, B, end, w = parts[v]; F = q if end else p; m = j == v; t = np.interp(F(A)+(u[m]-W[v])/w*(F(B)-F(A)), F(g), g); yield from ((x, end) for x in t)
    def solo(h, k): return [(h, n, e, k*(F(n)-F(h))) for e, F in ((0, p), (1, q))]
    for t, e in draw(solo(1., cu/(n-1)), cu): items.append((t, 1, e, -1, 0))
    for L in lanes:
        base = len(items); last = {}
        for i in range(L.S):
            e = int(L.s[i] > 0); pc = L.piece[i]; items.append((L.T[i], 0, e, last.get((pc, 1-e), -1), 0)); last[pc, e] = base+i
        own = [[] for _ in L.c]
        for a, b, A, B, k in zip(L.a, L.b, L.T[L.A], L.T[L.B], L.kap): own[a].append((A, B, 1, k*(q(B)-q(A)))); own[b].append((A, B, 0, k*(p(B)-p(A))))
        for h in range(len(L.c)):
            parts = [r for r in own[h]+solo(L.T[L.hub[h]], max(L.ks[h], 0)) if r[3] > 0]
            for t, e in draw(sorted(parts), int(L.c[h])): items.append((t, 1, e, base+L.hub[h], 2 if L.m[h] == 3 else 0))
    num = [None]*len(items); lo, hi, ed, N = 1, 0, [], 1+sum(1+a[4] for a in items)
    for i in sorted(range(len(items)), key=lambda i: items[i][:2]):
        ends = [items[i][2]]+[1-items[i][2]]*items[i][4]; got = []
        for e in ends:
            if e: got.append(N-1-hi); hi += 1
            else: got.append(lo); lo += 1
        num[i] = got[0]; ed += [(got[0], g) for g in got[1:]]
    ed += [(0 if a[3] < 0 else num[a[3]], num[i]) for i, a in enumerate(items)]                    # a box may begin before its hub, so edges are read off at the end
    assert lo+hi == N and len(ed) == N-1; ln = np.array([abs(a-b) for a, b in ed]); assert ln.min() > 0
    return np.abs(np.cumsum(np.bincount(ln, minlength=N))[1:]-np.arange(1, N)).max(), N, ed
if __name__ == "__main__":
    for e in (F(6, 13), F(6, 13)+F(1, 200), F(6, 13)-F(1, 200)):
        s = exponents(e); print(f"exponent {float(e):.4f}: smallest slack " + "; ".join(f"{k}: {float(v):+.3f}" for k, v in s.items()))
    rnd = np.random.default_rng(2)
    for text, rows in (("inside the range, N >= 64 R^4", ((1100, 5, 2), (5200, 4, 3), (16400, 3, 4))), ("outside it", ((400, 5, 5), (800, 4, 10), (1600, 4, 20)))):
        print("a class with a short spine, "+text+": N pieces of x steps, R nodes per step, w = 1/(8R)")
        for N, x, R in rows:
            q = [lane(N, x, R, 1/(8*R), rnd) for _ in range(2)]; print(f"  N={N:5d} x={x} R={R:3d} N/R^4={N/R**4:7.3f}: longest step / R {max(t[0] for t in q):.2f}; window boxes / w from {min(t[1] for t in q):.2f} to {max(t[2] for t in q):.2f}", flush=True)
    print("classes side by side, common P, Q; root with leaves; one class of few pieces with boxes to the end")
    for name, spec, few, cu in (("two classes", ((60, 40, 60), (200, 12, 20)), (3, 200, 300), 3000), ("three classes", ((80, 60, 90), (240, 20, 30), (500, 8, 12)), (4, 300, 600), 8000), ("mostly leaves at the root", ((100, 30, 40), (300, 10, 10)), (2, 400, 300), 40000)):
        for seed in range(5):
            rnd = np.random.default_rng(seed); L = [pieces(N, x, l, rnd, .06) for N, x, l in spec]+[pieces(*few, rnd, .06, True)]; n, y, P, Q, D, d, ch, k = together(L, cu)
            if not ch < 1e-6: print(f"  {name}, seed {seed}: n={n:.0f}: the iteration does not settle", flush=True); continue
            (g, tot), (g2, _) = laws(L, cu, n, y, P, Q), laws(L, cu, n, y, P, Q, True); pr = [l.ell/l.c for l in L if not l.solo]
            print(f"  {name}, seed {seed}: n={n:.0f}, {k+1} rounds; |D|/n <= {np.abs(D).max()/n:.3f}, p,q >= 0: {np.abs(d).max() <= 1+1e-9}; left over {min(map(min, pr)):.2f}..{max(map(max, pr)):.2f}; slots - tags {g:.0e} of {tot:.0f} (control {g2:.0f}); numbered: error {label(L, cu, n, y, P, Q, rnd)[0]}, sqrt n = {n**.5:.0f}", flush=True)
