#!/usr/bin/env python3
"""Route B of Lemma O2' on whole trees: a start of the case list, its spare (high, low, or through the
node y), ordinary sites beside start sites (prepaid places), three feeders with jumps, fresh slots.
Tested from the edges by common.check, and item 3 (no crowded interval) by counting.

Toy values: L = 32, step 240 for Lambda' = 30 L = 960, feeders with 70 000 neighbours.
usage: route_b.py [number of trees, default 60]"""
import random, sys, time
from collections import Counter
from common import close, number, check, parity_sum
from starts_hand import Tree, start, test
LL_, STEP, KAPPA, M1 = 32, 240, 81, 70000

def build(rng, mode):
    ext = ['', 'l', 'n', 'b', 'll', 'ln', 'nb', 'lb', 'nn']
    d = rng.choice((1, 2, 3, 3, 4, 4, 5, 5, 6))
    e = [rng.choice(ext[1:])] + [rng.choice(ext[:3]) if rng.random() < .7 else rng.choice(ext) for _ in range(d - 1)]
    if rng.random() < .4: e[0] = rng.choice(('l', 'll', 'lll')); e[1:3] = [''] * len(e[1:3])
    T = Tree([[]]); sp = [0]; bads = []
    for _ in range(d): sp.append(T.new(sp[-1]))
    core = list(sp)
    for x, k in zip(sp, e):
        for c in k:
            y = T.new(x); core.append(y)
            if c == 'n': core += [T.new(y), T.new(y)]
            if c == 'b':
                bads.append(y)
                for _ in range(24 + rng.randint(0, 1)):
                    z = T.new(y); T.new(z); T.new(z)
    f = sp[-1]
    root = f if mode == 'y' else rng.choice([x for x in core if x != f])
    if rng.random() < .5: T.new(root)
    spine = [T.new(root)]
    if mode == 'y' and rng.random() < .4: T.new(spine[0])                # y of even degree
    for _ in range(90000): spine.append(T.new(spine[-1]))
    fs = [f]
    for i, x in enumerate(spine):
        z = T.new(x)
        if i in (37, 57): fs.append(z)
    T.new(spine[-1])
    for h in fs:
        for _ in range(M1): T.new(h)
        if h != f and T.deg(h) % 2 == 0: T.new(h)
    if rng.random() < .5: T.new(f)
    return T, f, set(bads), spine, fs

def run(rng, mode):
    T, f, bad, spine, fs = build(rng, mode); N = len(T.adj) - 1; deg = T.deg; v = 0
    W = {x for x in range(N + 1) if deg(x) % 2 == 0}
    need = mode != 'y'
    name, L, R, fed = start(T, v, f, bad, W, need); how = test(T, v, f, bad, W, need, L, R, fed)
    X = L[f]; Y0 = len(R) + len(fed); pl = set(L) | set(R)
    pos = {**{x: ('L', a) for x, a in L.items()}, **{x: ('R', a) for x, a in R.items()}}
    y = x1 = g = None; j0 = a0 = None
    if mode == 'y': y = spine[0]; x1 = spine[1]
    else:
        hi = [(x, c) for x in R for c in T.adj[x] if c not in pl]
        lo = [(x, c) for x in L if x != f and L[x] < X and 2 * X - L[x] not in L.values() for c in T.adj[x] if c not in pl and c not in bad]
        if hi and not (lo and rng.random() < .5): z, x1 = rng.choice(hi); j0 = R[z]
        else: z, g = rng.choice(lo); a0 = L[z]
    st = list(pl) + [x for x in (y, x1, g) if x is not None]
    assert len(st) <= 12
    sts = set(st)
    near = [c for x in st if x != f for c in T.adj[x] if c not in sts]
    highs = [c for x in list(R) + [q for q in (y, g) if q is not None] for c in T.adj[x] if c not in sts]
    two = [c for x in near for c in T.adj[x] if c not in sts and len(T.adj[x]) < 9]
    fl = [c for c in T.adj[f] if c not in sts][:3]
    E = list(dict.fromkeys([w for w in W if w not in sts] + near[:10] + highs[:10] + rng.sample(two, min(8, len(two))) + fl[:rng.randint(0, 3)] + [spine[i] for i in (20, 44)]))
    rng.shuffle(E); ch = fs[1:] + E             # toy: feeders first, so that the jumps stay small
    order = close(T, st, [x for x in ch if x not in sts])
    # the numbers of y and of x1 or g, parity first: v1 is fixed with the start
    free = [w for w in W if w not in sts]
    if mode == 'y':
        j0 = Y0
        if y in W and not free and x1 not in W:
            pos[y] = ('R', j0)
            if parity_sum(T, pos): j0 += 1
        pos[y] = ('R', j0)
    v1 = LL_ + rng.randint(0, 3)
    def put():
        if x1 is not None: pos[x1] = ('L', v1 + X - j0)
        else: pos[g] = ('R', v1 + X - a0)
    put()
    if not free and parity_sum(T, pos): v1 += 1; put()
    pre, _ = number(T, pos, order, X, STEP, KAPPA, first=1)
    if parity_sum(T, pos):
        assert free; q = dict(pos)
        for w, _ in order: q.pop(w)
        pre, _ = number(T, q, order, X, STEP, KAPPA, free[0], first=1); pos = q
    sites = set(pos); assert parity_sum(T, pos) == 0
    feeders = sorted((pos[h][1], h) for h in fs); assert feeders[0][1] == f
    left = {a for s, a in pos.values() if s == 'L'}; right = {a for s, a in pos.values() if s == 'R'}
    usable = {h: iter([c for c in T.adj[h] if deg(c) == 1 and c not in sites]) for h in fs}
    S = 3 * M1 - 2000; Y = S - X
    cut = [0, M1 - 100, 2 * M1 - 200, Y]
    who = lambda s: feeders[0] if s < cut[1] else feeders[1] if s < cut[2] else feeders[2]
    # centres: spine nodes ten apart, away from sites
    cen = iter([spine[i] for i in range(100, 89990, 10)])
    C = []; planned = {}; jumps = []; stat = Counter(); xs = []; kept = {}
    def lput(a, x): assert a not in left; left.add(a); pos[x] = ('L', a)
    def spares(c): return [x for x in T.adj[c] if deg(x) == 1] + [x for x in T.adj[c] if deg(x) > 1][1:]
    sp_of = {}
    old = X; i = 0; dead = False
    for s in range(0, Y):
        p, h = who(s)
        for pl_ in range(s + old, min(s + p, S)):                   # a jump
            if pl_ in pre or s == 0: continue
            ok = [c for c in C if c[0] * 2 <= s and c[1] % 3 and not c[2] and pl_ - c[0] not in left and all(abs(pl_ - c[0] - z) >= LL_ // 4 for z in jumps)]
            assert ok, 'no spare for a jump'
            c = rng.choice(ok); c[2] = True; lput(pl_ - c[0], sp_of[c[3]].pop()); jumps.append(pl_ - c[0]); stat['jump'] += 1
        old = p
        if s % LL_ == 0 and s and not dead:                          # choose the fresh slot of this window
            win = range(s, s + LL_ // 4)
            if any(u + who(u)[0] >= S or u > Y - 1 for u in win): dead = True
            else:
                i += 1; j = 3 * i // 4; cand = []
                for u in win:
                    pu = who(u)[0]
                    if i == 1:
                        if u == v1: cand.append((u, None))
                        continue
                    x = u + pu - C[j - 1][0]
                    if u + pu in pre or x in left or u in right: continue
                    cand.append((u, x))
                assert cand, 'no fresh slot'
                planned[rng.choice(cand)[0]] = i
        pl_ = s + p
        if s in right:
            if g is not None and s == pos[g][1]:                    # the place behind g: kept spare of the first centre
                c = C[0]; assert not c[2] and pl_ not in pre; c[2] = True; lput(pl_ - c[0], sp_of[c[3]].pop()); stat['low spare'] += 1
            continue                                                 # start nodes; y is paid by f itself
        if pl_ >= S: pos[next(cen)] = ('R', s); right.add(s); stat['filler at the end'] += 1; continue
        if pl_ in pre: pos[next(cen)] = ('R', s); right.add(s); stat['filler, prepaid'] += 1; continue
        if s in planned:
            k = planned[s]; c = next(cen); pos[c] = ('R', s); right.add(s); sp_of[c] = spares(c)
            if k > 1: q = C[3 * k // 4 - 1]; lput(pl_ - q[0], sp_of[q[3]].pop(0)); xs.append(pl_ - q[0])
            C.append([s, k, False, c]); stat['fresh'] += 1; continue
        pos[next(usable[h])] = ('R', s); right.add(s)
    A, B = check(T, pos, X, Y, sites, True)
    # item 3: no crowded interval of local numbers on the left
    a = sorted(z - X for z in A if z >= X)
    for r in (LL_, 4 * LL_, 50 * LL_):
        lo_ = 0
        for hi_ in range(len(a)):
            while a[hi_] - a[lo_] >= r: lo_ += 1
            assert hi_ - lo_ + 1 <= 13 * r / LL_ + 12, 'crowded'
    offers = sum(1 for c in C if c[1] % 3 and not c[2])
    stat['prepaid'] = len(pre); stat['spare ' + (how if mode != 'y' else 'y')] += 1; stat['all W in start'] += not free and bool(W)
    return name, stat, offers

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    rng = random.Random(3); t0 = time.time(); names = Counter(); tot = Counter(); least = 10 ** 9
    for i in range(n):
        nm, st, off = run(rng, 'y' if i % 4 == 3 else 'spare'); names[nm] += 1; tot += st; least = min(least, off)
    print(f'{n} trees of about 390 000 nodes pass ({time.time()-t0:.0f} s); at least {least} offers left')
    print('  starts:', dict(sorted(names.items()))); print('  totals:', dict(tot))
