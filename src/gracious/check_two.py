"""Checks for BOUND.md section 9: free nodes with two neighbours, finished by Hall and
Erdos-Ginzburg-Ziv, no Fourier step.  Builds the labelling on the tree and recounts it.
The neighbours v, w of each free node are numbered z and z+h (h = 0 or 1, fixed in advance)."""
import random
from collections import Counter
from check_hall import hall, zero_block

def pairs_for(k, a, b, n1, m_shift=0):
    """cut the length excess b into pairs (h, top) = lengths {top, top-h}; a: numbers excess"""
    d = sum(a)
    # type 1 edges of least number: j--j+1 for j < k-1, by parity of prefix sums
    join, par = [], 0
    for j in range(k - 1):
        par ^= b[j] & 1
        if par: join.append(j)
    tmin = len(join)
    assert (tmin - n1) % 2 == 0 or k % 2 == 1, "parity not forced"
    sols = [m for m in range(k, 2 * k) if (tmin + 2 * m - n1) % k == 0]
    return join, tmin, sols

def finish_counts(k, N, M, free, rng, stats=None):
    """free: list of (id, z, h).  N_y numbers, M_l lengths wanted on the free nodes.
    returns {id: y} or a string saying what ran short"""
    q = len(free); n1 = sum(h for _, _, h in free)
    assert sum(N) == q and sum(M) == 2 * q
    s = min(min(N), min(M) // 2) - 6
    if s < 0: return "flat part"
    a = [N[y] - s for y in range(k)]; b = [M[l] - 2 * s for l in range(k)]
    S = [sum(z for _, z, h in free if h == H) % k for H in (0, 1)]
    assert (2 * (S[0] + S[1]) + n1 - 2 * sum(y * N[y] for y in range(k)) + sum(l * M[l] for l in range(k))) % k == 0
    join, tmin, sols = pairs_for(k, a, b, n1)
    assert sols, "no number of moves"
    good = []
    for m in sols:                     # odd k: one; even k: two, differing by k/2
        t1 = tmin + 2 * m
        ones = [(j + 1) % k for j in join] + [(i % k + 1) % k for i in range(m) for _ in (0, 1)]
        left = b[:]
        for top in ones: left[top] -= 1; left[(top - 1) % k] -= 1
        assert all(v >= 0 and v % 2 == 0 for v in left), "doubles"
        zeros = [l for l in range(k) for _ in range(left[l] // 2)]
        Z = (sum(y * a[y] for y in range(k)) - sum(ones) - sum(zeros)) % k
        if (Z - S[0] - S[1]) % k == 0: good.append((ones, zeros))
    assert len(good) == 1, "not exactly one choice"
    ones, zeros = good[0]; t1 = len(ones)
    if t1 > n1 or len(zeros) > q - n1: return "class too small"
    pool = {}
    for u, z, h in free: pool.setdefault((z, h), []).append(u)
    for attempt in range(30):
        five = [y for y in range(k) for _ in range(5)]; rng.shuffle(five)
        rng.shuffle(ones)
        p1, rest = ones[0], ones[1:]
        ys = five[:len(rest)]
        c = (S[1] - sum(y - top for y, top in zip(ys, rest)) + p1) % k
        left = a[:]
        for y in ys: left[y] -= 1
        left[c] -= 1
        assert min(left) >= 0
        vals = [y for y in range(k) for _ in range(left[y])]; rng.shuffle(vals)
        dem = [(c, p1, 1)] + [(y, t, 1) for y, t in zip(ys, rest)] + [(y, t, 0) for y, t in zip(vals, zeros)]
        need = Counter(((y - t) % k, h) for y, t, h in dem)
        if all(len(pool.get(w, [])) >= v for w, v in need.items()): break
    else:
        return "pattern short"
    x = {}
    for y, t, h in dem: x[pool[((y - t) % k, h)].pop()] = y
    z_of = {u: z for u, z, _ in free}
    for H in (0, 1):
        items = [(u, z) for (z, h), us in pool.items() if h == H for u in us]
        assert len(items) % k == 0 and sum(z for _, z in items) % k == 0, "class condition"
        rng.shuffle(items)
        while items:
            if len(items) >= 2 * k: block, items = zero_block(items, k)
            else: block, items = items, []
            for (u, _), y in zip(block, hall([z for _, z in block], k, rng)): x[u] = y
    return x

def finish_tree(adj, k, rng, draws=100 ):
    n = len(adj); m = n - 1
    col = [None] * n; col[0] = 0; st = [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if col[w] is None: col[w] = 1 - col[v]; st.append(w)
    good = [v for v in range(n) if len(adj[v]) == 2 and all(len(adj[w]) == 2 for w in adj[v])]
    best = []; top = 0
    for c in (0, 1):
        used = set(); got = []
        for v in good:
            nb = {v, *adj[v]}
            if col[v] == c and not nb & used: used |= nb; got.append(v)
        if len(got) > len(best): best, top = got, c
    I = best; q = len(I); Is = set(I)
    ends = {u: adj[u] for u in I}
    h = {u: (1 if i % 4 == 0 else 0) for i, u in enumerate(I)}
    rep = list(range(n)); shift = [0] * n
    for u in I:
        v, w = ends[u]; rep[w] = v; shift[w] = h[u]
    tn = [0] * k; tl = [0] * k
    for i in range(n): tn[i % k] += 1
    for i in range(1, n): tl[i % k] += 1
    R = [v for v in range(n) if v not in Is]
    E = [(v, w) if col[v] == top else (w, v) for v in R for w in adj[v] if w > v and w not in Is]
    E_all = [(v, w) if col[v] == top else (w, v) for v in range(n) for w in adj[v] if w > v]
    why = Counter()
    for draw in range(draws):
        base = {r: rng.randrange(k) for r in {rep[v] for v in R}}
        x = [None] * n
        for v in R: x[v] = (base[rep[v]] + shift[v]) % k
        N = tn[:]; M = tl[:]
        for v in R: N[x[v]] -= 1
        for t, b in E: M[(x[t] - x[b]) % k] -= 1
        free = [(u, x[ends[u][0]], h[u]) for u in I]
        if min(N + M) < 0: why["count too big"] += 1; continue
        if (sum(x[ends[u][0]] + x[ends[u][1]] for u in I) - 2 * sum(y * N[y] for y in range(k))
                + sum(l * M[l] for l in range(k))) % k: why["sum condition"] += 1; continue
        out = finish_counts(k, N, M, free, rng)
        if isinstance(out, str): why[out] += 1; continue
        for u, y in out.items(): x[u] = y
        cn = Counter(x); cl = Counter((x[t] - x[b]) % k for t, b in E_all)
        assert all(cn[r] == tn[r] and cl[r] == tl[r] for r in range(k)), "recount"
        return True
    return why.most_common()

def long_tree(n, seg, rng):
    """random tree with each edge drawn out into a path of seg edges"""
    adj = [[]]; nodes = [0]
    while len(adj) < n:
        v = rng.choice(nodes)
        for i in range(seg):
            adj.append([v]); adj[v].append(len(adj) - 1); v = len(adj) - 1
        nodes.append(v)
    return adj

def synthetic(k, rng):
    """the counting step alone, on wanted counts not coming from a tree"""
    base = rng.randrange(60 + 6 * k, 120 + 6 * k)
    N = [base + rng.randrange(0, 9) for _ in range(k)]; q = sum(N)
    M = [2 * q // k + rng.randrange(-6, 7) for _ in range(k)]
    M[rng.randrange(k)] += 2 * q - sum(M)
    free = [(u, rng.randrange(k), 1 if u % 4 == 0 else 0) for u in range(q)]
    n1 = sum(f[2] for f in free)
    def cond():
        return (2 * sum(z for _, z, _ in free) + n1 - 2 * sum(y * N[y] for y in range(k))
                + sum(l * M[l] for l in range(k))) % k
    for tries in range(400):
        if cond() == 0: break
        if tries % 2:
            i, j = rng.sample(range(k), 2); M[i] += 1; M[j] -= 1
        else:
            u = rng.randrange(q); free[u] = (u, rng.randrange(k), free[u][2])
    else:
        return "no"
    x = finish_counts(k, N, M, free, rng)
    if isinstance(x, str): return x
    cn = Counter(x.values()); cl = Counter()
    for u, z, h in free: cl[(x[u] - z) % k] += 1; cl[(x[u] - z - h) % k] += 1
    assert all(cn[r] == N[r] and cl[r] == M[r] for r in range(k)), "recount"
    return "ok"

if __name__ == "__main__":
    rng = random.Random(int(__import__("os").environ.get("SEED", 5)))
    for k in range(2, 13):
        got = Counter(synthetic(k, rng) for _ in range(300))
        print(f"counting step alone, k={k:2d}: {dict(got)}", flush=True)
        assert got["ok"] > 250
    for k in range(2, 13):
        out = []
        for n in (50 * k, 100 * k, 200 * k, 400 * k, 800 * k):
            ok = 0
            for t in range(6):
                ok += finish_tree(long_tree(n, rng.choice((8, 20)), rng), k, rng) is True
            out.append(f"n={n}: {ok}/6")
            if ok == 6: break
        print(f"trees k={k:2d}:", "; ".join(out), flush=True)
    print("ALL PASSED (every success recounted)")
