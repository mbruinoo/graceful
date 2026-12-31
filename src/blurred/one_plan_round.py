"""Turn exact leaf splits into real numberings (the rounding of ONE_PLAN.md section 3) and measure the error.
python3 one_plan_round.py > one_plan_round.out"""
import random, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from one_plan4 import split_graceful

def split(c, A, free, n, taken):
    H, M = len(c), len(free); V = H*M
    L = np.abs(free[None, :]-A[:, None]).ravel()
    hi = np.repeat(np.arange(H), M); bi = np.tile(np.arange(M), H)
    rows = np.concatenate([hi, H+bi, H+M+L-1]); cols = np.tile(np.arange(V), 3)
    Aeq = coo_matrix((np.ones(3*V), (rows, cols)), shape=(H+M+n-1, V)).tocsr()
    beq = np.concatenate([c, np.ones(M), 1-taken[1:]])
    R = linprog(np.zeros(V), A_eq=Aeq, b_eq=beq, method="highs")
    return (R.x.reshape(H, M), L.reshape(H, M)) if R.status == 0 else (None, None)

def round_split(x, L, c, n):
    H, M = x.shape; x = x.ravel().copy(); L = L.ravel(); D = 2*(int(np.log2(n))+2)
    def dyadic(key, size):
        s = 1
        while s < size:
            for a in range(0, size, s): yield (key >= a) & (key < a+s)
            s *= 2
    hubs = [np.repeat(np.arange(H), M) == h for h in range(H)]
    rows = list(dyadic(np.tile(np.arange(M), H), M))+list(dyadic(L, n))
    R = np.array(rows, float); Hr = np.array(hubs, float)
    while True:
        x[x < 1e-9] = 0; x[x > 1-1e-9] = 1
        fr = np.flatnonzero((x > 0) & (x < 1))
        if not len(fr): return x.reshape(H, M)
        A = np.vstack([Hr[Hr[:, fr].sum(1) > 0], R[R[:, fr].sum(1) > 2*D]])[:, fr]
        if len(A):
            _, s, Vt = np.linalg.svd(A); rank = int((s > 1e-8).sum())
        else: rank, Vt = 0, np.eye(len(fr))
        assert rank < len(fr)
        d = Vt[rank]
        with np.errstate(divide="ignore", invalid="ignore"):
            step = np.where(d > 1e-10, (1-x[fr])/d, np.where(d < -1e-10, -x[fr]/d, np.inf))
        x[fr] += step.min()*d

def go(name, par, g, p, c):
    N = len(par); n = N+sum(c)
    lab = np.array([v if v < p else v+n-N for v in g]); free = np.arange(p, p+n-N)
    core = [abs(lab[par[v]]-lab[v]) for v in range(1, N)]
    taken = np.zeros(n)
    for l in core: taken[l] += 1
    hubs = [v for v in range(N) if c[v]]; cc = np.array([c[v] for v in hubs]); A = lab[hubs]
    x, L = split(cc, A, free, n, taken)
    if x is None: print(f"{name}: no exact split", flush=True); return
    y = round_split(x, L, cc, n)
    assert (np.rint(y.sum(1)) == cc).all() and y.sum() == n-N
    leaves = sorted((b, h) for h in range(len(hubs)) for b in np.flatnonzero(y[h] > .5))
    lens = core+[abs(int(free[j])-int(A[h])) for j, (b, h) in enumerate(leaves)]
    lens = np.array(lens); assert len(lens) == n-1
    err = max(abs(int((lens <= t).sum())-t) for t in range(n))
    print(f"{name:40s} n={n:4d} error={err:2d}  (sqrt n = {n**.5:.0f})", flush=True)

if __name__ == "__main__":
    for N, k in ((20, 1), (20, 4), (30, 2), (30, 8), (40, 10)):
        rng = random.Random(N*k); par = [None]+list(range(N-1))
        g = [N-1-v//2 if v % 2 else v//2 for v in range(N)]
        c = [0]*N
        for _ in range(N*k): c[rng.randrange(N)] += 1
        go(f"path core {N}, {k} leaves per node on average", par, g, (N+1)//2, c)
    for s in (1, 2, 4):
        rng = random.Random(s); par = [None]+[rng.randrange(v) for v in range(1, 14)]
        g, p = split_graceful(par, rng)
        w = [rng.paretovariate(1.0) for _ in par]
        go(f"random core 14 seed {s}, skew leaves", par, g, p, [int(300*v/sum(w)) for v in w])
