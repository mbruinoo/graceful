"""Where do the counts first look Gaussian?  Target = the mean, no tilt.
ratio = (integral of f) / (integral of g), estimated with h drawn from the Gaussian:
1 means the point probability is the Gaussian one.  delta=2: patterns are uniform pairs
(what a random numbering gives).  delta=1: free leaves of a random tree."""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
from math import log
from check_bound import setup, averages

def leaf_patterns(k, q, rng):
    n = int(2.9 * q) + 10
    while True:
        pru = rng.integers(0, n, n - 2)
        deg = np.bincount(pru, minlength=n) + 1
        import heapq
        heap = [i for i in range(n) if deg[i] == 1]; heapq.heapify(heap); d = deg.copy()
        par = []
        for p in pru:
            l = heapq.heappop(heap)
            if deg[l] == 1: par.append(p)
            d[p] -= 1
            if d[p] == 1: heapq.heappush(heap, p)
        # keep at most k-1 leaves per parent
        cnt = {}; keep = []
        for p in par:
            cnt[p] = cnt.get(p, 0) + 1
            if cnt[p] <= k - 1: keep.append(p)
        if len(keep) >= q:
            x = rng.integers(0, k, n)
            return x[np.array(keep[:q])][:, None]
        n = int(n * 1.3)

def ratio(k, Zt, S, rng):
    r = Zt.shape[2]; out = []
    A = Zt.reshape(-1, r)
    B = 100
    for i in range(0, S, B):
        w = rng.standard_normal((B, r))
        X = (w @ A.T).reshape(B, len(Zt), k)
        c = np.cos(X).mean(2); s = np.sin(X).mean(2)
        lf = (0.5 * np.log(c * c + s * s)).sum(1) + (w ** 2).sum(1) / 2
        ph = np.arctan2(s, c).sum(1)
        out.append(np.exp(lf) * np.cos(ph))
    v = np.concatenate(out)
    return v.mean(), v.std() / len(v) ** .5

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for k in (5, 11, 31):
        for d in (2, 1):
            L = log(k)
            sizes = [("k ln k", k * L), ("3 k ln k", 3 * k * L), ("k^2/2", k * k / 2), ("k^2", k * k),
                     ("2 k^2", 2 * k * k), ("4 k^2", 4 * k * k), ("8 k^2", 8 * k * k)]
            for name, q in sizes:
                q = int(round(q)); t = time.time()
                if q < 2 * k or (k == 31 and q > 4 * k * k): continue
                pats = rng.integers(0, k, (q, 2)) if d == 2 else leaf_patterns(k, q, rng)
                Zt, w = setup(k, pats)
                if w.min() < 1e-9: print(f"k={k} delta={d} q={q}: degenerate"); continue
                ET2, EQ, ER4, _ = averages(k, Zt)
                S = 4000 if k < 31 else (2000 if q <= 2000 else 800)
                m, se = ratio(k, Zt, S, rng)
                print(f"k={k:2d} delta={d} q={q:5d} ({name:8s}) E T^2={ET2:8.3f} first-order ratio={np.exp(ER4-ET2/2):.3f} "
                      f"sampled ratio={m:.3f} +- {se:.3f}  ({time.time()-t:.0f}s)", flush=True)
