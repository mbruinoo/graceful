"""Referee A, own implementation of BOUND.md sections 8 and 9, at the theorems' own sizes.
usage: run.py C|B k [seed]   (n = smallest allowed by the theorem, +1)."""
import sys, math, itertools, time
import numpy as np

def chain_tree(n, lens, attach):
    """parent array (parent[i]<i) made of chains; chain j has lens[j] nodes, hung at attach(j, start)."""
    par = np.arange(n) - 1
    start = 1
    for j, l in enumerate(lens):
        if start >= n: break
        par[start] = attach(j, start)
        start += l
    assert start >= n
    return par

def tree_C(n, kind, rng):
    if kind == 'path':
        return np.arange(n) - 1
    if kind.startswith('cubic'):        # subdivided binary skeleton, the tight case for q>=n/18
        l = int(kind[5:])
        cnt = n // l + 2
        # chain j (j>=1) hangs at the end of chain (j-1)//2
        ends = []
        par = np.arange(n) - 1
        start = 1; j = 0; ends = [0]
        while start < n:
            a = ends[j // 2]
            par[start] = a
            end = min(start + l, n) - 1
            ends.append(end); start = end + 1; j += 1
        return par
    if kind == 'rand':                  # random attachment of random long chains to random old nodes
        lens = rng.integers(8, 60, size=n // 8 + 2)
        return chain_tree(n, lens, lambda j, s: int(rng.integers(0, s)))
    raise ValueError(kind)

def depth_parity(par):
    p = par.tolist(); d = [0] * len(p)
    for i in range(1, len(p)):
        d[i] = d[p[i]] ^ 1
    return np.array(d, dtype=np.int8)

def residues(N, k, lo):
    c = np.zeros(k, np.int64)
    for r in range(k):
        c[r] = len(range(lo + (r - lo) % k, N, k))
    return c

def zero_types(k):
    return [c for c in itertools.combinations_with_replacement(range(k), k) if sum(c) % k == 0]

def hall(c, k):
    for y in itertools.permutations(range(k)):
        if len({(y[i] - c[i]) % k for i in range(k)}) == k:
            return y
    raise AssertionError('Hall fails %r' % (c,))

def finish_blocks(nodes_by_z, k, y):
    """EGZ split of the left-over free nodes (lists by z) into zero-sum blocks, then Hall; fills y."""
    ptr = [0] * k
    cnt = [len(v) for v in nodes_by_z]
    nblocks = 0
    for t in zero_types(k):
        need = np.bincount(t, minlength=k)
        r = min(cnt[z] // need[z] for z in range(k) if need[z])
        if r == 0: continue
        ys = hall(t, k)
        for z in range(k):
            cnt[z] -= r * need[z]
        for i, z in enumerate(t):
            ids = nodes_by_z[z][ptr[z]:ptr[z] + r]
            ptr[z] += r
            y[ids] = ys[i]
        nblocks += r
    assert sum(cnt) == 0, ('EGZ remainder', cnt)
    return nblocks

def recount(par, top, x, k):
    n = len(par)
    nodes = np.bincount(x, minlength=k)
    ch = np.arange(1, n); p = par[1:]
    ln = np.where(top[ch], x[ch] - x[p], x[p] - x[ch]) % k
    assert np.array_equal(nodes, residues(n, k, 0)), 'node counts'
    assert np.array_equal(np.bincount(ln, minlength=k), residues(n, k, 1)), 'length counts'

def demand(y, top, k):
    return np.bincount((y - top) % k, minlength=k)

def run_C(k, kind, seed, nfac=1.0):
    rng = np.random.default_rng(seed)
    L = math.log(32 * k * k)
    m = math.ceil(nfac * 3e5 * k * L); n = m + 1; w = n / k
    par = tree_C(n, kind, rng)
    assert np.all(par[1:] < np.arange(1, n))
    deg = np.bincount(par[1:], minlength=n) + 1; deg[0] -= 1
    Lv = int((deg == 1).sum())
    assert Lv < n / 9, ('too many leaves', Lv, n / 9)
    child = np.full(n, -1); child[par[1:]] = np.arange(1, n)
    good = (deg == 2); good[0] = False
    good &= np.where(good, (deg[par] == 2) & (deg[child] == 2), False)
    col = depth_parity(par)
    cc = 0 if (good & (col == 0)).sum() >= (good & (col == 1)).sum() else 1
    top = (col == cc)
    used = bytearray(n); P = par.tolist(); C = child.tolist(); I = []
    for u in np.nonzero(good & top)[0].tolist():
        a, b = P[u], C[u]
        if not (used[u] or used[a] or used[b]):
            used[u] = used[a] = used[b] = 1; I.append(u)
    I = np.array(I); q = len(I)
    assert q >= n / 18, ('q', q, n / 18)
    V = par[I].copy(); Wn = child[I].copy()
    swap = rng.random(q) < .5
    V, Wn = np.where(swap, Wn, V), np.where(swap, V, Wn)
    n1 = math.ceil(q / 4)
    h = np.zeros(q, np.int64); h[rng.permutation(q)[:n1]] = 1
    taun, taul = residues(n, k, 0), residues(n, k, 1)
    inR = np.ones(n, bool); inR[I] = False
    ch = np.arange(1, n); p = par[1:]
    Redge = inR[ch] & inR[p]
    ch, p = ch[Redge], p[Redge]
    assert len(ch) == m - 2 * q
    ys = np.arange(k)
    Delta = math.sqrt(6 * n * L / k)
    tries = 0
    while True:
        tries += 1
        assert tries < 60 * k
        x = rng.integers(0, k, n)          # independent uniform numbers on the merged tree
        x[Wn] = (x[V] + h) % k
        nc = np.bincount(x[inR], minlength=k)
        lc = np.bincount(np.where(top[ch], x[ch] - x[p], x[p] - x[ch]) % k, minlength=k)
        N = taun - nc; M = taul - lc
        assert N.sum() == q and M.sum() == 2 * q
        z = x[V]
        if (int((2 * z + h).sum()) - int(2 * (ys * N).sum() - (ys * M).sum())) % k: continue
        if np.abs(N - q / k).max() > Delta + 1 or np.abs(M - 2 * q / k).max() > Delta + 1: continue
        nzh = np.bincount(z * 2 + h, minlength=2 * k)
        if (nzh[0::2] < (q - n1) / k / 2).any() or (nzh[1::2] < n1 / k / 2).any(): continue
        break
    s = int(min(N.min(), (M // 2).min())) - 6
    a = N - s; b = M - 2 * s; d = q - k * s
    beta = 2 * Delta + 9
    assert s >= 0 and a.min() >= 6 and a.max() <= beta and b.min() >= 12 and a.sum() == d and b.sum() == 2 * d
    # step 5,6
    J = [j for j in range(k - 1) if int(b[:j + 1].sum()) % 2]
    good_m = []
    for mm in range(k, 2 * k):
        if (len(J) + 2 * mm - n1) % k: continue
        rest = b.copy(); ones = []
        for j in J:
            rest[j] -= 1; rest[j + 1] -= 1; ones.append(j + 1)
        dbl = None
        assert (rest % 2 == 0).all() and rest.min() >= 0
        dbl = rest // 2
        for i in range(mm):
            j = i % k; j1 = (j + 1) % k
            dbl[j] -= 1; dbl[j1] -= 1; ones += [j1, j1]
        assert dbl.min() >= 0
        Z = (int((ys * a).sum()) - sum(ones) - int((ys * dbl).sum())) % k
        if Z == int(z.sum()) % k: good_m.append((mm, ones, dbl))
    assert len(good_m) == 1, ('m choices', len(good_m))
    mm, ones, dbl = good_m[0]
    t1 = len(ones); assert 2 * k <= t1 < 5 * k and t1 == len(J) + 2 * mm
    # check lengths of the pairs
    got = np.zeros(k, np.int64)
    for t in ones: got[t] += 1; got[(t - 1) % k] += 1
    got += 2 * dbl
    assert np.array_equal(got, b)
    # step 7
    tops1 = np.array(ones); tops0 = np.repeat(ys, dbl)
    S1 = int(z[h == 1].sum()) % k
    lim1 = 11 + 6 * math.log(8 * k); lim0 = 2 * beta + 6 * math.log(8 * k)
    y7 = 0
    while True:
        y7 += 1; assert y7 < 40
        others = rng.permutation(np.repeat(ys, 5))[:t1 - 1]
        yP = (S1 - int((others - tops1[1:]).sum()) + int(tops1[0])) % k
        y1 = np.concatenate([[yP], others])
        left = a - np.bincount(y1, minlength=k); assert left.min() >= 0
        y0 = rng.permutation(np.repeat(ys, left)); assert len(y0) == len(tops0) == d - t1
        c1, c0 = demand(y1, tops1, k), demand(y0, tops0, k)
        if c1.max() <= lim1 and c0.max() <= lim0: break
    assert (c1 <= nzh[1::2]).all() and (c0 <= nzh[0::2]).all(), ('supply', c0, nzh)
    y = np.full(q, -1)
    nblocks = 0
    for cls, yy, tp in ((1, y1, tops1), (0, y0, tops0)):
        zz = (yy - tp) % k
        left_by_z = []
        for v in range(k):
            ids = np.nonzero((z == v) & (h == cls))[0]
            mine = yy[zz == v]
            y[ids[:len(mine)]] = mine
            left_by_z.append(ids[len(mine):])
        nl = sum(len(v) for v in left_by_z); assert nl % k == 0
        nblocks += finish_blocks(left_by_z, k, y)
    assert nblocks == s and y.min() >= 0
    x[I] = y
    recount(par, top, x, k)
    worst = max(c0 / np.maximum(1, nzh[0::2]))
    print(f'C ok k={k} {kind} n={n} leaves={Lv} q/n={q/n:.4f} tries={tries} m={mm} |J|={len(J)} s={s} type0 demand/supply={worst:.3f}', flush=True)

def tree_B(n, kind, k, rng):
    c = k - 1
    if kind == 'comb':          # spine, each spine node gets c leaves
        step = c + 1
        idx = np.arange(n)
        par = np.where(idx % step == 0, idx - step, idx - idx % step)
        par[0] = -1
        return par
    if kind == 'edge':          # just n/9 leaves (commoner colour), the rest one path
        nl = math.ceil(n / 9) + 1; P = n - nl
        par = np.arange(n) - 1
        at = 2 * (np.arange(nl) // c) + 1
        assert at.max() < P
        par[P:] = at
        return par
    if kind == 'rand':          # half path, then leaves at random spine nodes, <= c each
        P = n // 2
        par = np.arange(n) - 1
        slots = np.repeat(np.arange(P), c)[:-1]
        slots = slots[slots != P - 2] if False else np.concatenate([np.repeat(np.arange(P - 2), c), np.repeat(P - 2, c - 1), np.repeat(P - 1, c)])
        par[P:] = rng.permutation(slots)[:n - P]
        return par
    raise ValueError(kind)

def run_B(k, kind, seed):
    rng = np.random.default_rng(seed)
    L = math.log(32 * k * k); c = k - 1
    m = math.ceil(max(7e4 * k * L, 180 * c * k * math.log(8 * k * k))); n = m + 1
    par = tree_B(n, kind, k, rng)
    deg = np.bincount(par[1:], minlength=n) + 1; deg[0] -= 1
    leaf = (deg == 1); leaf[0] = False
    assert (deg == 1).sum() >= n / 9
    assert np.bincount(par[leaf], minlength=n).max() <= c
    col = depth_parity(par)
    cc = 0 if (leaf & (col == 0)).sum() >= (leaf & (col == 1)).sum() else 1
    top = (col == cc)
    I = np.nonzero(leaf & top)[0]; q = len(I); assert q >= n / 18
    V = par[I]
    taun, taul = residues(n, k, 0), residues(n, k, 1)
    inR = np.ones(n, bool); inR[I] = False
    ch = np.arange(1, n); p = par[1:]; R = inR[ch] & inR[p]; ch, p = ch[R], p[R]
    ys = np.arange(k); Delta = math.sqrt(3 * n * L / k); tries = 0
    while True:
        tries += 1; assert tries < 60 * k
        x = rng.integers(0, k, n)
        N = taun - np.bincount(x[inR], minlength=k)
        M = taul - np.bincount(np.where(top[ch], x[ch] - x[p], x[p] - x[ch]) % k, minlength=k)
        z = x[V]
        assert N.sum() == q == M.sum()
        if (int(z.sum()) + int((ys * M).sum()) - int((ys * N).sum())) % k: continue
        nz = np.bincount(z, minlength=k)
        if nz.min() < q / (2 * k): continue
        if np.abs(N - q / k).max() > Delta + 1 or np.abs(M - q / k).max() > Delta + 1: continue
        break
    s = int(min(N.min(), M.min())); a = N - s; b = M - s; d = q - k * s
    assert s >= 0 and max(a.max(), b.max()) <= 2 * Delta + 2
    ya = np.repeat(ys, a); lb = np.repeat(ys, b)
    lim = 2 * (2 * Delta + 2) + 6 * math.log(4 * k)
    assert lim <= q / (2 * k)
    while True:
        yy = rng.permutation(ya); zz = (yy - lb) % k
        cz = np.bincount(zz, minlength=k)
        if cz.max() <= lim: break
    y = np.full(q, -1); left = []
    for v in range(k):
        ids = np.nonzero(z == v)[0]; mine = yy[zz == v]
        y[ids[:len(mine)]] = mine; left.append(ids[len(mine):])
    assert finish_blocks(left, k, y) == s
    x[I] = y
    recount(par, top, x, k)
    print(f'B ok k={k} {kind} n={n} q/n={q/n:.3f} tries={tries} s={s}', flush=True)

if __name__ == '__main__':
    which, k, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1
    for kind in sys.argv[4].split(','):
        t = time.time()
        (run_C if which == 'C' else run_B)(k, kind, seed)
        print(f'   {time.time()-t:.1f}s', flush=True)
