"""A toy run of the process of section 4.3 (steps of 1/100 in place of continuous time): random rows, one test for each object."""
import numpy as np, math
def run(H, K, R, s, gap, sigma, rng):
    m = H*R//K; rows = np.array([rng.choice(H, K, replace=False) for _ in range(m)])
    chance = .9; ok = rng.random(H) < chance                       # tests
    w = np.full(m, 1/(1.1*R)); w = np.where(ok[rows].all(1), w/chance**K, 0)
    w0 = m/(1.1*R)
    load = lambda w: np.bincount(rows.ravel(), np.repeat(w, K), H)
    L = load(w); w = w*np.minimum(1, 1/np.maximum(L, 1e-12))[rows].prod(1)*(1 - gap)
    trimmed = w0*1.0 - w.sum(); alive = np.ones(H, bool); G = 0; killed = 0.; T = math.log(1/s); n = int(100*T); dt = T/n
    for _ in range(n):
        L = load(w); over = (L >= 1) & alive
        if over.any(): h = over[rows].any(1); killed += w[h].sum(); w[h] = 0; L = load(w)
        U = np.zeros(m)                                            # rate of rings meeting e, by inclusion and exclusion up to pairs
        U = K - 0*U; pr = {}
        live = np.nonzero(w)[0]; r = rows[live]; key = np.concatenate([np.sort(r[:, [a, b]], 1) @ [H, 1] for a in range(K) for b in range(a)]) if len(live) else np.array([])
        if len(live):
            u, inv = np.unique(key, return_inverse=True); pl = np.bincount(inv, np.tile(w[live], K*(K-1)//2))
            hv = pl >= sigma
            if hv.any():
                h = hv[inv].reshape(-1, len(live)).any(0); killed += w[live[h]].sum(); w[live[h]] = 0
            U[live] = K - pl[inv].reshape(-1, len(live)).sum(0)
        ring = np.nonzero(rng.random(m) < w*dt)[0]; pad = alive & (rng.random(H) < np.clip(1 - L, 0, 1)*dt)
        w *= np.exp((U - 1)*dt); dead = pad.copy()
        for f in ring:
            if not dead[rows[f]].any(): G += 1; dead[rows[f]] = True
        if dead.any(): alive &= ~dead; w[dead[rows].any(1)] = 0
    return w0, G, w.sum(), killed, trimmed
rng = np.random.default_rng(5)
for K, R, s, gap in ((3, 600, .2, .3), (4, 1200, .3, .3)):
    v = np.array([run(1500, K, R, s, gap, .5, rng) for _ in range(6)]); start = v[:, 0] - v[:, 4]
    print("K=%d R=%d s=%.1f, mean of 6 runs, share of the starting weight: selected %.3f, left %.3f, deleted %.3f, sum %.3f" % ((K, R, s) + tuple(v[:, j].sum()/start.sum() for j in (1, 2, 3)) + (v[:, 1:4].sum()/start.sum(),)))
