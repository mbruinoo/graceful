"""UNEVEN.md run on real trees of depth 3: root, hubs, children, leaves.  Groups of hubs, exact shares, children refilled cell by cell.
One lane of hubs; order, signs and rounding are simple stand-ins; what is exact in the proof is asserted.  sh uneven.sh"""
import sys, random
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from shared_leaves import error, number as old_number
PHI = (5**.5-1)/2

def fill(S, boxes):
    """Filling lemma, one own node per step: z_i = 1 + z_i * sum_{J containing i} w_J/Z_J. Newton in the cumulative times c (sparse)."""
    a = np.array([b[0] for b in boxes]+list(range(S))); b = np.array([x[1] for x in boxes]+list(range(1, S+1))); w = np.array([x[2] for x in boxes]+[1.]*S)
    assert (b > a).all(); c = np.arange(S+1)*w.sum()/S; f = lambda c: c[-1]-(w*np.log(c[b]-c[a])).sum()
    for it in range(300):
        Z = c[b]-c[a]; g = np.bincount(a, w/Z, S+1)-np.bincount(b, w/Z, S+1); g[-1] += 1; q = w/Z**2
        H = coo_matrix((np.concatenate([q, q, -q, -q]), (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), (S+1, S+1)).tocsc()[1:, 1:]
        st = np.concatenate([[0], -splu(H).solve(g[1:])]); dec = -(g*st).sum()
        if dec < 1e-16*w.sum(): break
        d = (st[b]-st[a])/Z; t = min(1, .9/max(1e-300, -d.min())); f0 = f(c)
        while f(c+t*st) > f0-1e-4*t*dec and t > 1e-9: t /= 2
        c = c+t*st
    z = np.diff(c); r = np.zeros(S+1); k = len(boxes); np.add.at(r, a[:k], w[:k]/(c[b]-c[a])[:k]); np.add.at(r, b[:k], -w[:k]/(c[b]-c[a])[:k])
    assert np.abs(1+z*np.cumsum(r)[:S]-z).max() < 1e-4*z.max(), "filling not solved"
    return z

def plan(hubs, A, rng, trace=None):
    """hubs[i] = list of leaf counts of hub i's children. Groups of about 2A hubs (first one A)."""
    N = len(hubs); kinds = sorted({int(c).bit_length() for h in hubs for c in h})
    V = np.array([[1]+[f for k in kinds for f in (sum(c.bit_length() == k for c in h), sum(c for c in h if c.bit_length() == k))] for h in hubs], float)
    mass = np.array([1+len(h)+sum(h) for h in hubs], float); n1 = mass.sum()
    Vs = V/V.max(0).clip(1); lam_, Q = np.linalg.eigh(Vs.T@Vs/N); ok = lam_ > 1e-9; Vn = Vs@Q[:, ok]/np.sqrt(lam_[ok])       # rescaled: average square 1 in every direction
    dev = Vn-Vn.mean(0); left = np.ones(N, bool); cur = np.zeros(Vn.shape[1]); order = []
    for _ in range(N):
        m = np.abs(cur+dev).max(1); m[~left] = 1e9; j = int(m.argmin()); left[j] = False; cur += dev[j]; order.append(j)
    nb = (N-A)//(4*A); assert nb >= 1
    groups = [order[:A]]; rest = order[A:]; cur = np.zeros(Vn.shape[1]); cuts = [round(len(rest)*q/nb) for q in range(nb+1)]
    for q in range(nb):
        G = ([], [])
        for i in rest[cuts[q]:cuts[q+1]]:
            s = 0 if np.abs(cur+Vn[i]).max() <= np.abs(cur-Vn[i]).max() else 1; cur += Vn[i]*(1-2*s); G[s].append(i)
        groups += [G[0], G[1]]
    X = [V[groups[0]].sum(0)]; th = {i: 1. for i in groups[0]}; worst = 0
    for G in groups[1:]:
        tot = V[G].sum(0); x = tot-X[-1]
        r = (x-tot/2)/V.max(0).clip(1); W = Vs[G]; keep = V.max(0) > 0; nn = len(G)      # smallest largest shift, by a linear program
        lp = linprog([0]*nn+[1], A_eq=np.hstack([W[:, keep].T, np.zeros((keep.sum(), 1))]), b_eq=r[keep], bounds=[(-.5, .5)]*nn+[(0, .5)],
                     A_ub=np.vstack([np.hstack([np.eye(nn), -np.ones((nn, 1))]), np.hstack([-np.eye(nn), -np.ones((nn, 1))])]), b_ub=np.zeros(2*nn), method="highs")
        assert lp.status == 0, f"no shares between 0 and 1: group of {nn} hubs too small"
        eta = lp.x[:nn]; worst = max(worst, np.abs(eta).max())
        assert np.abs(W.T@eta-r).max() < 1e-6, "shares do not solve the balance"
        for i, e in zip(G, eta): th[i] = .5+e
        X.append(x)
    assert worst <= .5, f"share outside [0,1]: {worst:.2f} (groups too small)"
    B = len(groups)-1; mu = lambda x: x[0]+sum(x[1+2*a]+x[2+2*a] for a in range(len(kinds)))
    tau = np.concatenate([[0], np.cumsum([2*mu(x) for x in X[:-1]]+[mu(X[-1])])]); assert abs(tau[-1]-n1) < 1e-6*n1
    side = [1 if b % 2 == 0 else -1 for b in range(B+1)]                 # +1 = low
    items = []                                                          # (time, order, side, key)
    for b, G in enumerate(groups):
        for i in G: items.append((tau[b], 0, side[b], ('h', i)))
    leaves = []                                                         # (kid key, own side, [(t0,t1,amount,kind)])
    for a, k in enumerate(kinds):
        cells = [[] for _ in range(B+1)]                                 # kids planned in cell b: (rounded time, side, hub, index)
        for b, G in enumerate(groups):
            ks = sorted((hubs[i][j], i, j) for i in G for j in range(len(hubs[i])) if hubs[i][j].bit_length() == k)
            rt, lf, u = [], [], rng.random()
            for c, i, j in ks:
                u += th[i]
                if u >= 1: u -= 1; rt.append((c, i, j))
                else: lf.append((c, i, j))
            for lst, cell in ((rt, b), (lf, b-1)):
                if not lst: continue
                assert cell >= 0; o = rng.random(); pos = sorted(range(len(lst)), key=lambda q: (q*PHI+o) % 1); alt = rng.random() < .5
                for r, q in enumerate(pos):
                    t = tau[cell]+(tau[cell+1]-tau[cell])*(r+.5)/len(lst); sd = -side[b]
                    if cell == B: alt = not alt; sd = 1 if alt else -1
                    cells[cell].append((t, sd, lst[q][1], lst[q][2], lst[q][0]))
        kid = sorted(x for c in cells for x in c)
        if k == 0: items += [(t, 1, sd, ('k', i, j)) for t, sd, i, j, c in kid]; continue
        lam = [x[2+2*a] for x in X]; bd = np.concatenate([[0], np.cumsum(lam[:-1]), [sum(lam[:-1])+lam[-1]/2]])   # planned leaves per end at each tau
        line = {1: [x for x in kid if x[1] > 0], -1: [x for x in kid if x[1] < 0]}; units = [dict(((1, []), (-1, []))) for _ in range(B+1)]
        for sd in (1, -1):
            cum = 0
            for x in line[sd]:
                lo, hi = cum, cum+x[4]; cum = hi
                for b in range(B+1):
                    e = bd[b+1] if b < B else 1e18; p, q = max(lo, bd[b]), min(hi, e)
                    if q-p > 1e-9: units[b][sd].append((x, q-p, 'start' if lo < bd[b]-1e-9 else 'end' if hi > e+1e-9 else 'in'))
        law, when, first = {}, {}, {}
        for sd in line:
            cum = 0
            for x in line[sd]: first[x] = cum; cum += x[4]
        for b in range(B+1):
            U = units[b]; ins = sorted({x for sd in U for x, _, w in U[sd] if w == 'in'}, key=lambda x: (first[x], x)); idx = {x: r+1 for r, x in enumerate(ins)}; S = len(ins)+1
            st = lambda x, w: 0 if w == 'start' else S if w == 'end' else idx[x]
            lo, hi = [[[st(x, w), x, am] for x, am, w in U[sd]] for sd in (1, -1)]; tl, th_ = sum(z[2] for z in lo), sum(z[2] for z in hi); boxes, own = [], []
            if b < B: assert abs(tl-th_) < 1e-6 and abs(tl-lam[b]) < 1e-6
            big = lo if tl > th_ else hi; ex = abs(tl-th_)               # last cell: the longer line keeps lone leaves
            while ex > 1e-9:
                z = big[-1]; am = min(ex, z[2]); boxes.append((z[0], S, am)); own.append(((z[1],), 'lone')); z[2] -= am; ex -= am
                if z[2] <= 1e-9: big.pop()
            w = 2.**k; h2, acc = [], 0                                  # turn the high line by w
            for z in hi:
                am = min(z[2], max(0, w-acc)); acc += z[2]
                if am > 1e-9: h2.append([z[0], z[1], am])
                z[2] -= am
            hi = [z for z in hi if z[2] > 1e-9]+h2; i = j = 0
            while i < len(lo) and j < len(hi):
                am = min(lo[i][2], hi[j][2]); p, q = sorted((lo[i][0], hi[j][0])); assert p < q, "a match of length zero"
                boxes.append((p, q, 2*am)); own.append(((lo[i][1], hi[j][1]), 'pair')); lo[i][2] -= am; hi[j][2] -= am
                i += lo[i][2] <= 1e-9; j += hi[j][2] <= 1e-9
            z = fill(S, boxes); c = np.concatenate([[0], np.cumsum(z)]); T = tau[b]+(tau[b+1]-tau[b])*c/c[-1]
            for x, r in idx.items(): when[x] = T[r]
            for sd in U:
                for x, _, w_ in U[sd]:
                    if w_ == 'start': when[x] = tau[b]
            for (p, q, am), (xs, kd) in zip(boxes, own):
                for x in xs: law.setdefault(x, []).append((T[p], T[q], am/len(xs), kd))
        for x in kid: items.append((when[x], 1, x[1], ('k', x[2], x[3]))); leaves.append((('k', x[2], x[3]), x[1], x[4], law[x]))
    for key, own, c, parts in leaves:
        o = rng.random(); alt = rng.random() < .5; tot = q = 0; s = sum(p[2] for p in parts); assert abs(s-c) < 1e-6
        for t0, t1, w, kd in parts:
            while q < c and q+o < tot+w+(1e-6 if (t0, t1, w, kd) == parts[-1] else 0):
                t = t0+(t1-t0)*min(1, (q+o-tot)/w)
                if kd == 'pair': sd = -own
                else: alt = not alt; sd = 1 if alt else -1
                items.append((t, 2, sd, ('l', key))); q += 1
            tot += w
        assert q == c, (q, c)
    items.sort(key=lambda z: z[:2]); n = len(items)+1; p, q, lab, lf = 1, n-1, {}, []
    for t, _, sd, key in items:
        if sd > 0: v = p; p += 1
        else: v = q; q -= 1
        if key[0] == 'l': lf.append((v, key[1]))
        else: lab[key] = v
    assert p == q+1
    cnt = np.zeros(n+1, int)
    for key, v in lab.items(): cnt[v if key[0] == 'h' else abs(v-lab['h', key[1]])] += 1
    for v, key in lf: cnt[abs(v-lab[key])] += 1
    assert cnt[0] == 0 and cnt.sum() == n-1
    return int(np.abs(np.cumsum(cnt)[:n]-np.arange(n)).max()), n, worst, len(groups), lab, lf

def tree(N, m, rng, three=False):
    """two independent loads per hub: m children with about a_i leaves, m with about b_i, a_i in 4..7, b_i in 16..31; numbers of children vary too.
    three: a third load, m children with about c_i leaves, c_i in 64..127"""
    out = []
    for _ in range(N):
        a, b = rng.uniform(4, 8), rng.uniform(16, 32); m1, m2 = rng.randrange(m, 2*m), rng.randrange(m, 2*m)
        out.append([min(7, max(4, int(a+rng.random()-.5))) for _ in range(m1)]+[min(31, max(16, int(b+rng.random()-.5))) for _ in range(m2)]+[0]*rng.randrange(m+1))
        if three: c = rng.uniform(64, 128); out[-1] += [min(127, max(64, int(c+rng.random()-.5))) for _ in range(rng.randrange(m, 2*m))]
    return out

if __name__ == "__main__":
    for arg in sys.argv[1:]:
        N, m, seed, A, *th3 = map(int, arg.split(',')); rng = random.Random(seed); hubs = tree(N, m, rng, bool(th3)); best = None
        for s in range(3):
            r = plan(hubs, A, random.Random(100*seed+s)); best = r if best is None or r[0] < best[0] else best
        e, n, w, g = best[:4]; inner = 1+N+sum(c > 0 for h in hubs for c in h); msg = ""
        if inner < 2500:
            par, lv = [None], [0]
            for h in hubs:
                par.append(0); lv.append(sum(c == 0 for c in h)); x = len(par)-1
                for c in h:
                    if c: par.append(x); lv.append(c)
            q = [old_number(par, lv, X, E, random.Random(1)) for X, E in ((3*m, 3), (inner**.5, inner**.5/2))]; msg = f"  one-layer plan {min(error(par, a, b, n) for a, b, _ in q)}"
        print(f"{3 if th3 else 2} loads, hubs {N:5d} children per hub ~{sum(map(len, hubs))/N:.0f} n={n:7d} inner {inner:6d}  {g:3d} groups of ~{2*A}  largest share shift {w:.2f}  error {e:3d}   sqrt(inner) {inner**.5:.0f} n^(1/3) {n**(1/3):.0f} sqrt n {n**.5:.0f}{msg}", flush=True)
