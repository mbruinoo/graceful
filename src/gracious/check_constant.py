"""Runs the whole construction of CONSTANT.md and recounts the labelling.  No step is random in an
essential way (random choices only break ties).  python3 check_constant.py   (under 3 minutes)"""
import random, itertools, math
from collections import Counter, defaultdict
from check_hall import hall, zero_block

def block_numbers(i, e, k):
    """(top number, bottom number) in copy (i, e), 0 <= i < k, e in {0,1}"""
    if k % 2: return i, 2 * i % k
    eps = int(i >= k // 2)
    return i, (2 * i + (eps if e == 0 else 1 - eps)) % k

def colours(adj):
    col = [None] * len(adj); col[0] = 0; st = [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if col[w] is None: col[w] = 1 - col[v]; st.append(w)
    return col

def label(adj, k, s, rng, delta, control=False):
    """delta=1: the free nodes are leaves; delta=2: middles of 5-node path stretches.
    s = largest piece.  Returns ('ok', stats) or (reason, stats)."""
    n = len(adj); col = colours(adj); deg = [len(a) for a in adj]
    tn = [len(range(y, n, k)) for y in range(k)]; tl = [len(range(l or k, n, k)) for l in range(k)]
    if delta == 1:
        cand = [v for v in range(n) if deg[v] == 1]
        top = max((0, 1), key=lambda c: sum(col[v] == c for v in cand))
        I = [v for v in cand if col[v] == top]
    else:
        good = [v for v in range(n) if deg[v] == 2 and all(deg[w] == 2 for w in adj[v])]
        best = []; top = 0
        for c in (0, 1):
            used = set(); got = []
            for v in good:
                nb = {v, *adj[v]}
                if col[v] == c and not nb & used: used |= nb; got.append(v)
            if len(got) > len(best): best, top = got, c
        I = best
    Is = set(I); q = len(I)
    rep = list(range(n)); hw = [0] * n; merged = {}           # merged node -> (v, w, h, free node)
    if delta == 2:
        for j, u in enumerate(I):
            v, w = adj[u]; h = int(j % 4 == 0); rep[w] = v; hw[w] = h; merged[v] = (v, w, h, u)
    R = [v for v in range(n) if v not in Is]
    core = sorted({rep[v] for v in R})
    g = {r: set() for r in core}
    for a in R:
        for b in adj[a]:
            if b not in Is: g[rep[a]].add(rep[b])
    if delta == 1:
        deco = {r: (int(col[r] == top), deg[r], sum(w in Is for w in adj[r])) for r in core}
        coef = {r: (deg[r] if col[r] == top else -deg[r]) - 1 for r in core}
    else:
        deco = {r: (int(col[r] == top), deg[r], int(r in merged), merged[r][2] if r in merged else 0) for r in core}
        coef = {r: -8 if r in merged else (deg[r] if col[r] == top else -deg[r]) - 2 for r in core}
    # reserve: two nodes of each nonzero coefficient; a value met once is kept apart
    byc = defaultdict(list)
    for r in core:
        if coef[r]: byc[coef[r]].append(r)
    F, once, repeated = [], [], []
    for c, vs in byc.items():
        if len(vs) == 1: once += vs
        else: F += rng.sample(vs, 2); repeated.append(c)
    G = math.gcd(k, *repeated)
    # cut into pieces of at most s nodes
    Z = set(F) | set(once)
    par = {core[0]: None}; order = [core[0]]
    for v in order:
        for w in g[v]:
            if w != par[v]: par[w] = v; order.append(w)
    size = {}
    for v in reversed(order):
        size[v] = 0 if v in Z else 1 + sum(size[w] for w in g[v] if w != par[v])
        if size[v] > s: Z.add(v); size[v] = 0
    # pieces by shape
    def shift(r, c):                          # does the edge of H from r to c carry r's +h?
        return merged[r][2] if r in merged and any(rep[b] == c for b in adj[merged[r][1]]) else 0
    def canon(v, p):
        kids = sorted((((shift(v, w), shift(w, v), code), nodes) for w in g[v] if w != p and w not in Z
                       for code, nodes in [canon(w, v)]), key=lambda t: t[0])
        return ((deco[v], tuple(t[0] for t in kids)), [v] + [x for t in kids for x in t[1]])
    shapes = defaultdict(list)
    for v in order:
        if v not in Z and (par[v] is None or par[v] in Z):
            code, nodes = canon(v, par[v]); shapes[code].append(nodes)
    z = {}                                    # number of a core node
    per = k if k % 2 else 2 * k
    left = set(Z); inblock = 0
    for pieces in shapes.values():
        full = len(pieces) // per * per
        for j, nodes in enumerate(pieces[:full]):
            i, e = j % k, (j // k) % 2
            t, b = block_numbers(i, e, k)
            for v in nodes: z[v] = t if col[v] == top else b
        inblock += sum(map(len, pieces[:full]))
        for nodes in pieces[full:]: left.update(nodes)
    el = Counter()                             # lengths of the tree edges inside the copies
    blockn = set(z)
    x0 = {}
    for r in blockn:
        x0[r] = z[r]
        if r in merged: x0[merged[r][1]] = (z[r] + merged[r][2]) % k
    for a, xa in x0.items():
        for b in adj[a]:
            if b in x0 and col[a] == top: el[(xa - x0[b]) % k] += 1
    assert len({el[l] for l in range(k)}) == 1, "copies not flat in lengths"
    if control and inblock:                   # control: every copy gets the same numbers
        for v in z: z[v] = 1 % k
    x = [None] * n
    def put(r):                               # numbers of the tree nodes standing on core node r
        x[r] = z[r]
        if r in merged: x[merged[r][1]] = (z[r] + merged[r][2]) % k
    for r in list(z): put(r)
    length = lambda a, b: ((x[a] - x[b]) if col[a] == top else (x[b] - x[a])) % k
    ln, ll = [0] * k, [0] * k                 # loads made by the nodes outside blocks
    def ends(r): return (r,) if r not in merged else merged[r][:2]
    def try_numbers(r, y):
        ys = [y] if r not in merged else [y, (y + merged[r][2]) % k]
        ls = []
        for a, ya in zip(ends(r), ys):
            for b in adj[a]:
                if b not in Is and x[b] is not None:
                    ls.append(((ya - x[b]) if col[a] == top else (x[b] - ya)) % k)
        return ys, ls
    def commit(r, y):
        ys, ls = try_numbers(r, y); z[r] = y; put(r)
        for v in ys: ln[v] += 1
        for l in ls: ll[l] += 1
    S = sum(range(n))
    def cond():                               # the sum condition; every node outside I numbered
        return (sum(((deg[v] if col[v] == top else -deg[v]) - delta) * x[v] for v in R) - (1 - delta) * S) % k
    # once-met coefficients: small numbers meeting the condition mod G
    for vals in itertools.product(range(G), repeat=len(once)):
        ok = (sum(coef[r] * y for r, y in zip(once, vals))
              + sum(coef[r] * z[r] for r in z)
              + (sum(-4 * merged[r][2] for r in merged) - (1 - delta) * S if delta == 2 else 0)) % G == 0
        if ok: break
    else: return "no small numbers", {}
    for r, y in zip(once, vals): commit(r, y)
    Fs = set(F)
    rest = [v for v in order if v in left and v not in Fs and v not in once]
    for r in rest:
        best, score = [], None
        for y in range(k):
            ys, ls = try_numbers(r, y)
            sc = (max([ln[v] for v in ys] + [ll[l] for l in ls]), sum(ln[v] for v in ys) + sum(ll[l] for l in ls))
            if score is None or sc < score: best, score = [y], sc
            elif sc == score: best.append(y)
        commit(r, rng.choice(best))
    # reserve: uniform among solutions of the sum condition, keeping loads low
    avg = max(1, sum(ln) // k, sum(ll) // k)
    for bound in range(avg + 1, avg + 400, 3):
        allowed = []
        for r in F:
            a = [y for y in range(k) if all(ln[v] < bound for v in try_numbers(r, y)[0])
                 and all(ll[l] < bound for l in try_numbers(r, y)[1])]
            allowed.append(a)
        if not all(allowed): continue
        found = False
        for t in range(40 * k):
            ys = [rng.choice(a) for a in allowed]
            for r, y in zip(F, ys): z[r] = y; put(r)
            if cond() == 0: found = True; break
        for r in F:
            x[r] = None
            if r in merged: x[merged[r][1]] = None
        if found: break
    else: return "reserve", {}
    for r, y in zip(F, ys): commit(r, y)
    assert cond() == 0
    # finish
    N, M = tn[:], tl[:]
    for v in R: N[x[v]] -= 1
    for a in R:
        for b in adj[a]:
            if b > a and b not in Is: M[length(a, b)] -= 1
    if delta == 1: free = [(u, x[adj[u][0]], 0) for u in I]
    else: free = [(u, x[v], h) for v, (v_, w, h, u) in merged.items()]
    pool = defaultdict(list)
    for u, zz, h in free: pool[(zz, h)].append(u)
    have = {w: len(us) for w, us in pool.items()}
    stats = dict(n=n, q=q, shapes=len(shapes), outside=len(left) / n, spread=max(N) - min(N), per=q / k)
    off = 0 if delta == 1 else 8
    s0 = min(min(N), min(M) // delta) - off
    if s0 < 0: return "no flat part", stats
    a = [N[y] - s0 for y in range(k)]; b = [M[l] - delta * s0 for l in range(k)]
    if delta == 1:
        pairs = [(l, 0) for l in range(k) for _ in range(b[l])]     # (top, type)
        fixed = {}
    else:
        n1 = sum(h for _, _, h in free)
        join, par_ = [], 0
        for j in range(k - 1):
            par_ ^= b[j] & 1
            if par_: join.append(j)
        for m in range(k, 2 * k):
            if (len(join) + 2 * m - n1) % k: continue
            ones = [(j + 1) % k for j in join] + [(t % k + 1) % k for t in range(m) for _ in (0, 1)]
            rem = b[:]
            for t in ones: rem[t] -= 1; rem[(t - 1) % k] -= 1
            assert all(v >= 0 and v % 2 == 0 for v in rem)
            zeros = [l for l in range(k) for _ in range(rem[l] // 2)]
            Zsum = sum(y * a[y] for y in range(k)) - sum(ones) - sum(zeros)
            if (Zsum - sum(zz for _, zz, _ in free)) % k == 0: break
        else: return "no number of moves", stats
        pairs = [(t, 1) for t in ones] + [(t, 0) for t in zeros]
        fixed = {}                              # reserved doubles: value v gets top 2v
        want = defaultdict(list)
        for v in range(k): want[2 * v % k].append(v)
        for p, (t, h) in enumerate(pairs):
            if h == 0 and want[t]: fixed[p] = want[t].pop()
        assert len(fixed) == k
    # give each pair a number y, then swap until no pattern is over-asked
    vals = a[:]
    for v in fixed.values(): vals[v] -= 1
    vals = [y for y in range(k) for _ in range(vals[y])]; rng.shuffle(vals)
    it = iter(vals)
    y = [fixed[p] if p in fixed else next(it) for p in range(len(pairs))]
    key = lambda p: ((y[p] - pairs[p][0]) % k, pairs[p][1])
    use = Counter(key(p) for p in range(len(pairs)))
    cap = lambda w: have.get(w, 0) - (delta == 2)
    free_p = [p for p in range(len(pairs)) if p not in fixed]
    for step in range(200000):
        over = [w for w in use if use[w] > cap(w)]
        if not over: break
        w0 = rng.choice(over); p = rng.choice([p for p in free_p if key(p) == w0]) if step < 5000 else None
        if p is None: return "swaps stuck", stats
        for t in range(2000):
            p2 = rng.choice(free_p)
            if y[p2] == y[p]: continue
            new1 = ((y[p2] - pairs[p][0]) % k, pairs[p][1]); new2 = ((y[p] - pairs[p2][0]) % k, pairs[p2][1])
            if use[new1] + (new1 == new2) < cap(new1) and use[new2] < cap(new2):
                use[key(p)] -= 1; use[key(p2)] -= 1; y[p], y[p2] = y[p2], y[p]
                use[new1] += 1; use[new2] += 1
                break
        else: return "swaps stuck", stats
    else: return "swaps stuck", stats
    if delta == 2:
        S1 = sum(zz for _, zz, h in free if h == 1) % k
        Z1 = sum(y[p] - t for p, (t, h) in enumerate(pairs) if h == 1) % k
        P = next(p for p, (t, h) in enumerate(pairs) if h == 1)
        want_y = (y[P] + S1 - Z1) % k
        Qp = next(p for p, v in fixed.items() if v == want_y)
        y[P], y[Qp] = y[Qp], y[P]
    for p, (t, h) in enumerate(pairs):
        w = ((y[p] - t) % k, h)
        if not pool[w]: return "pattern short", stats
        x[pool[w].pop()] = y[p]
    for H in range(delta):
        items = [(u, zz) for (zz, h), us in pool.items() if h == H for u in us]
        assert len(items) % k == 0 and sum(zz for _, zz in items) % k == 0, "class condition"
        lists = defaultdict(list)
        for u, zz in items: lists[zz].append(u)
        while k % 2 and len(lists) == k and all(lists.values()):   # one of each number: adds to 0
            block = [(lists[zz].pop(), zz) for zz in range(k)]
            for (u, _), yy in zip(block, hall([zz for _, zz in block], k, rng)): x[u] = yy
        items = [(u, zz) for zz, us in lists.items() for u in us]
        rng.shuffle(items)
        while items:
            if len(items) >= 2 * k: block, items = zero_block(items, k)
            else: block, items = items, []
            for (u, _), yy in zip(block, hall([zz for _, zz in block], k, rng)): x[u] = yy
    cn = Counter(x); cl = Counter(length(a, b) for a in range(n) for b in adj[a] if b > a)
    assert all(cn[r] == tn[r] and cl[r] == tl[r] for r in range(k)), "recount"
    return "ok", stats

def bushy(n, rng):
    adj = [[] for _ in range(n)]; open_ = [0]
    for v in range(1, n):
        i = rng.randrange(len(open_)); p = open_[i]
        adj[p].append(v); adj[v].append(p); open_.append(v)
        if len(adj[p]) == 3: open_[i] = open_[-1]; open_.pop()
    return adj

def stringy(n, rng, seg=30):
    adj = [[]]; ends = [0]
    while len(adj) < n:
        v = rng.choice(ends)
        if len(adj[v]) >= 3: continue
        for i in range(seg):
            adj.append([v]); adj[v].append(len(adj) - 1); v = len(adj) - 1
        ends.append(v)
    for a in adj: rng.shuffle(a)              # so that either side of a free node may carry the +h
    return adj

if __name__ == "__main__":
    for k in range(2, 60):                     # the block of copies is exactly flat
        cn = Counter(); cl = Counter()
        for i in range(k):
            for e in (0, 1):
                t, b = block_numbers(i, e, k); cn[("t", t)] += 1; cn[("b", b)] += 1; cl[(t - b) % k] += 1
        assert set(cn.values()) == {2} and set(cl.values()) == {2} and len(cl) == k
    print("copies: exactly flat for k = 2..59")
    rng = random.Random(int(__import__("os").environ.get("SEED", 2)))
    for name, maker, delta, n, s in (("bushy", bushy, 1, 60000, 6), ("stringy", stringy, 2, 60000, 12)):
        for k in (2, 3, 8, 11, 30, 31, 64, 101):
            res = [label(maker(n, rng), k, s, rng, delta) for t in range(2)]
            st = res[0][1]
            print(f"{name:7s} n={n} k={k:3d} C={n//k:6d}: {[r for r, _ in res]}  shapes {st.get('shapes')}, "
                  f"outside copies {st.get('outside', 0):.2f}, spread of wanted counts {st.get('spread')}", flush=True)
    r, _ = label(bushy(60000, rng), 11, 6, rng, 1, control=True)
    print("control (all copies numbered alike):", r); assert r != "ok"
    print("done (every 'ok' recounted)")
