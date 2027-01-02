#!/usr/bin/env python3
"""The case list of theoremM_B.md, section 4, carried out on real trees and tested from the edges.

start(T, v, f, bad, W, need) follows the written cases line by line and never searches: each line
builds one start.  test() knows nothing of the cases: it gets the numbers and the tree.

Trees: every small core (all trees with few nodes, smallest first), every node that is no leaf as v,
every node as f, every choice of at most two bad nodes, and a large part hung at every node or nowhere.
f gets 40 or 41 leaves; a bad node gets 24 or 25 neighbours of degree 3.  "Bad" is then a mark, as
mu*n edges do not fit in a small tree.  Then random larger cores.

usage: starts_hand.py [largest core, default 7] [random trees, default 60000]
"""
import random, sys, collections

USED = collections.Counter()

class Tree:
    def __init__(s, adj): s.adj = [list(a) for a in adj]
    def new(s, x):
        i = len(s.adj); s.adj.append([x]); s.adj[x].append(i); return i
    def deg(s, x): return len(s.adj[x])

def toward(T, v):
    """parent and distance from v"""
    par = {v: None}; dist = {v: 0}; q = [v]
    for x in q:
        for y in T.adj[x]:
            if y not in par: par[y] = x; dist[y] = dist[x] + 1; q.append(y)
    return par, dist, q

def start(T, v, f, bad, W, need):
    """returns name, left {node: number}, right {node: number}, fed (right numbers paid by f)"""
    par, dist, order = toward(T, v)
    d = dist[f]; deg = T.deg; N = len(T.adj) - 1
    onway = {f}; x = f
    while par[x] is not None: x = par[x]; onway.add(x)
    big = len(W) >= 12                     # some node of W is outside every start
    inW = (lambda x: False) if big else (lambda x: x in W)
    kids = lambda x: [y for y in T.adj[x] if y != par[x]]
    leaf = lambda x: deg(x) == 1
    go = lambda x: next(y for y in kids(x) if y in onway)          # the child towards f
    path = [v]
    while path[-1] != f: path.append(go(path[-1]))
    def rich(b, k):
        """k small neighbours of the bad node b: away from v and f, not in W, no neighbour in W but b"""
        out = [c for c in kids(b) if c not in onway and not leaf(c) and c not in bad and c not in W
               and all(y == b or y not in W for y in T.adj[c]) and deg(c) <= 6]
        assert len(out) >= k, 'bad node too poor'
        return out[:k]
    def even(L, R, used=None):
        s = sum(a for x, a in L.items() if inW(x)) + sum(N - a for x, a in R.items() if inW(x))
        if big or any(x not in L and x not in R for x in W): return True
        return s % 2 == 0
    def pick(*c):
        for name, L, R, fed in c:
            if even(L, R): return name, L, R, fed
        raise AssertionError('no even start among ' + ' '.join(x[0] for x in c))

    if v == f: return '0', {f: 0}, {}, []
    if v in bad:                                                                         # Case 1
        w, t = rich(v, 2); y, b = kids(w)[:2]
        return pick(('1a', {v: 0, f: 1, y: 2}, {w: 0, t: 1}, []),
                    ('1b', {v: 0, y: 1, f: 2, b: 4}, {w: 0, t: 2}, [1]))
    if d == 1:                                                                           # Case 2
        a = ('2a', {f: 0}, {v: 0}, [])
        if even(a[1], a[2]): return a
        ss = [x for x in T.adj[v] if x != f]; s = ss[0]
        ok = len(ss) > 1 or any(c not in bad for c in kids(s))
        if ok or not need: return '2b', {s: 0, f: 1}, {v: 0}, []
        b = kids(s)[0]; c, c2 = rich(b, 2)
        return '2c', {v: 0, b: 1, f: 2, kids(c)[0]: 3}, {s: 0, c: 1, c2: 2}, []
    zs = [z for z in T.adj[v] if z in bad]
    if zs:                                                                               # Case 3
        z = zs[0]; u = next(x for x in T.adj[v] if x != z); t, t2 = rich(z, 2)
        r, r1 = kids(t)[0], kids(t2)[0]
        A = ('3a', {z: 0, f: 1, u: 2}, {v: 0, t: 1}, [])
        B = ('3b', {z: 0, r: 1, f: 2, u: 3}, {v: 0, t: 1}, [])
        C = ('3c', {u: 0, z: 1, f: 2, r: 3}, {v: 0, t: 1, t2: 2}, [])
        D = ('3d', {u: 0, z: 1, r1: 2, f: 3, r: 4}, {v: 0, t: 1, t2: 2}, [])
        return pick(C, D) if inW(f) else pick(A, B, C)
    if d == 2:                                                                           # Case 4
        w = path[1]; t = next(x for x in T.adj[v] if x != w)
        for x in T.adj[v]:
            if x != w and not leaf(x): t = x
        c = [('4a', {v: 0, f: 1}, {w: 0}, []), ('4b', {v: 0, f: 1}, {t: 0, w: 1}, [])]
        if not inW(w):
            r = [x for x in kids(w) if x != f]
            c = [c[0]] + ([('4c', {v: 0, r[0]: 1, f: 2}, {w: 0}, [])] if r else [])
        return pick(*c)
    nl = [x for x in T.adj[v] if not leaf(x)]
    U = lambda w, t, u: ('5U', {v: 0, f: 1, u: 2}, {w: 0, t: 1}, [])
    if len(nl) >= 2:                                                                     # Case 5A
        w = path[1]; t = next(x for x in nl if x != w)
        if inW(w) != inW(t) or (not inW(w) and not inW(f)) or (inW(w) and inW(f)):
            return pick(U(w, t, kids(w)[0]), U(t, w, kids(t)[0]))
        if not inW(w):                                                                   # f in W
            y, b = kids(w)[:2]
            if inW(y): y, b = b, y
            if any(x not in (v, f, y, b) for x in W) or inW(y): return pick(U(w, t, b))
            return pick(('5Ab', {v: 0, y: 1, f: 2, b: 4}, {w: 0, t: 2}, [1]))
        out = [x for x in W if x not in (v, w, t)]
        if out:
            x = out[0]
            return pick(U(w, t, kids(w)[0])) if kids(w)[0] != x else pick(U(t, w, kids(t)[0]))
        u = path[2]
        if u in bad:
            c, = rich(u, 1)
            return pick(('5Aa', {v: 0, u: 1, f: 2, kids(t)[0]: 3}, {w: 0, t: 2, c: 3}, [1]))
        if d == 3: return pick(('5Ap', {w: 0, f: 1}, {v: 0, u: 1}, []))
        return pick(('5M', {w: 0, f: 1, t: 2}, {v: 0, u: 1}, []))
    w = nl[0]; leaves = [x for x in T.adj[v] if leaf(x)]; t = leaves[0]
    assert w == path[1]
    u = path[2]
    def betas(w, b):
        c, c2 = rich(b, 2); r = kids(c)[0]
        return [('5b1', {v: 0, b: 1, f: 2, r: 3}, {w: 0, c: 1, c2: 2}, []),
                ('5b2', {v: 0, b: 1, f: 2, r: 3}, {t: 0, w: 1, c: 2, c2: 3}, [])]
    def near():                                                     # the path v, w, u, f and its shifts
        base = ('5p0', {w: 0, f: 1}, {v: 0, u: 1}, [])
        c = [base, ('5p1', {t: 0, w: 1, f: 2}, {v: 0, u: 1}, [])]
        r = [x for x in kids(w) if x != u]
        if r: c.append(('5p2', {w: 0, f: 1}, {v: 0, r[0]: 1, u: 2}, []))
        r = [x for x in kids(u) if x != f]
        if r: c.append(('5p3', {w: 0, r[0]: 1, f: 2}, {v: 0, u: 1}, []))
        return pick(*c)
    M = ('5M', {w: 0, f: 1, t: 2}, {v: 0, u: 1}, [])
    if deg(w) >= 3:                                                                      # Case 5B
        if big: return U(w, t, u)
        bs = [b for b in kids(w) if b in bad]
        if bs:
            b = bs[0]
            if inW(w): return pick(*betas(w, b))
            if not inW(b): return pick(betas(w, b)[0])
            return pick(U(w, t, next(x for x in kids(w) if x != b)))
        if d == 3: return near()
        out = [x for x in W if x not in (v, w, f)]
        if out: return pick(U(w, t, next(x for x in kids(w) if x != out[0])))
        a = U(w, t, u)
        if even(a[1], a[2]): return a
        if W == {v, f}: return pick(M)
        r = kids(u)[0]
        if W == {v, w}:
            u2 = next(x for x in kids(w) if x != u)
            return pick(('5d4', {t: 0, w: 1, f: 2, r: 3}, {v: 0, u: 1, u2: 2}, []))
        return pick(('5d1', {w: 0, r: 1, f: 2, t: 3}, {v: 0, u: 1}, []))
    # Case 5C
    if u in bad: return pick(*betas(w, u))
    if d == 3: return near()
    if even(M[1], M[2]): return M
    if inW(f): return pick(('5d1', {w: 0, kids(u)[0]: 1, f: 2, t: 3}, {v: 0, u: 1}, []))
    assert W in ({v, w}, {v, w, u})
    if deg(v) >= 4: return pick(('5e1', {t: 0, w: 1, f: 2, leaves[1]: 3}, {v: 0, u: 1}, []))
    bs = [b for b in kids(u) if b in bad]
    if bs:
        b = bs[0]; c, c2 = rich(b, 2)
        return pick(('5e2', {t: 0, w: 1, b: 2, f: 3, kids(c)[0]: 4}, {v: 0, u: 1, c: 2, c2: 3}, []))
    s = path[3]
    if d == 4: return pick(('5e3', {v: 0, u: 1, f: 2}, {t: 0, w: 1, s: 2}, []))
    if deg(u) >= 3:
        s2 = next(x for x in kids(u) if x != s)
        return pick(('5e4', {v: 0, u: 1, f: 2, kids(s)[0]: 3}, {t: 0, w: 1, s: 2, s2: 3}, []))
    bs = [b for b in kids(s) if b in bad]
    if bs:
        b = bs[0]; c, c2 = rich(b, 2)
        return pick(('5e6', {v: 0, u: 1, b: 2, f: 3, kids(c)[0]: 4}, {t: 0, w: 1, s: 2, c: 3, c2: 4}, []))
    g = path[4]
    if d == 5: return pick(('5e7', {t: 0, w: 1, s: 2, f: 3}, {v: 0, u: 1, g: 2}, []))
    g2 = next(x for x in kids(s) if x != g)
    return pick(('5e8', {t: 0, w: 1, s: 2, f: 3, kids(g)[0]: 4}, {v: 0, u: 1, g: 2, g2: 3}, []))

def test(T, v, f, bad, W, need, L, R, fed):
    """from the edges only"""
    N = len(T.adj) - 1
    assert len(set(L.values())) == len(L) and len(set(R.values())) == len(R) and not set(L) & set(R)
    assert L.get(v) == 0 or R.get(v) == 0, 'v not at an end'
    assert f in L and not set(R) & bad, 'f high or a bad node high'
    X = L[f]; assert X <= 3
    lv, rv = set(L.values()), set(R.values())
    assert set(range(X + 1)) <= lv and max(lv) <= 4, 'hole on the left'
    assert not rv & set(fed)
    Y = len(R) + len(fed); assert rv | set(fed) == set(range(Y)), 'hole on the right'
    places = [X + j for j in fed]; low = []
    for x in list(L) + list(R):
        for y in T.adj[x]:
            if x in L and y in R: places.append(L[x] + R[y])
            elif x in L and y in L and x < y: low.append(abs(L[x] - L[y]))
            assert not (x in R and y in R), 'two high nodes joined'
    assert sorted(places) == list(range(X + Y)), 'places wrong'
    assert len(set(low)) == len(low) <= 1
    free = [w for w in W if w not in L and w not in R]
    if W and not free:
        assert (sum(L.get(w, 0) for w in W) + sum(N - R[w] for w in W if w in R)) % 2 == 0, 'odd sum'
    if need:                                   # a spare: of a high node; or a low one, as in section 3.3
        pl = set(L) | set(R)
        hi = any(y not in pl for x in R for y in T.adj[x])
        lo = any(y not in pl and y not in bad for x in L if x != f and L[x] < X and 2 * X - L[x] not in lv
                 for y in T.adj[x])
        assert hi or lo, 'no spare'
        return 'high' if hi else 'low'
    return ''

def dress(core, f, bads, place, pf, pb, large):
    T = Tree(core)
    for i, b in enumerate(bads):
        for _ in range(24 + (pb >> i & 1)):
            c = T.new(b); T.new(c); T.new(c)
    if place is not None:
        q = [T.new(place)]
        for x in q:
            if len(q) < large: q += [T.new(x), T.new(x)]
        # every node of q has degree 3 or 1
        for x in q:
            if T.deg(x) == 2: T.new(x)
    for _ in range(40 + pf): T.new(f)
    return T

def one(T, v, f, bads):
    W = {x for x in range(len(T.adj)) if T.deg(x) % 2 == 0}
    assert len(W) % 2 == len(T.adj) % 2
    need = False
    if v != f:
        seen = {v}; q = [v]
        for x in q:
            for y in T.adj[x]:
                if y != f and y not in seen: seen.add(y); q.append(y)
        need = sum(T.deg(x) > 1 for x in seen) > 20
    name, L, R, fed = start(T, v, f, set(bads), W, need)
    how = test(T, v, f, set(bads), W, need, L, R, fed)
    USED[name] += 1; USED['spare ' + (how or 'not asked')] += 1
    if W and not [w for w in W if w not in L and w not in R]: USED['all of W in the start'] += 1
    if len(W) >= 12: USED['W large'] += 1

def trees(n):
    """all trees with n nodes, by adding a leaf and dropping repetitions"""
    def canon(adj):
        m = len(adj)
        def code(x, p): return '(' + ''.join(sorted(code(y, x) for y in adj[x] if y != p)) + ')'
        return min(code(x, None) for x in range(m))
    cur = [[[1], [0]]]
    for m in range(3, n + 1):
        seen = {}
        for a in cur:
            for x in range(m - 1):
                b = [list(z) for z in a]; b[x].append(m - 1); b.append([x]); seen.setdefault(canon(b), b)
        cur = list(seen.values())
    return cur

if __name__ == '__main__':
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    rnd = int(sys.argv[2]) if len(sys.argv) > 2 else 60000
    for n in range(2, top + 1):
        cnt = 0; big = 45
        for core in trees(n):
            nodes = range(n)
            subs = [()] + [(a,) for a in nodes] + ([(a, b) for a in nodes for b in nodes if a < b] if n <= 7 else [])
            for f in nodes:
                for bads in subs:
                    for place in [None] + list(nodes):
                        for pf in (0, 1):
                            for pb in range(1 << len(bads)):
                                T = dress(core, f, bads, place, pf, pb, big)
                                for v in nodes:
                                    if T.deg(v) > 1: one(T, v, f, bads); cnt += 1
        print(f'cores with {n} nodes: {cnt} cases, every start passes', flush=True)
    rng = random.Random(5)
    for i in range(rnd):
        n = rng.randint(6, 30); way = rng.choice((1, 2, 3, 9))
        adj = [[]]
        for x in range(1, n):
            p = rng.randrange(max(0, x - way), x); adj.append([p]); adj[p].append(x)
        if rng.random() < .7:                                     # few nodes of even degree
            for x in range(n):
                if len(adj[x]) % 2 == 0 and rng.random() < .8: adj.append([x]); adj[x].append(len(adj) - 1)
        m = len(adj); f = rng.randrange(m); bads = tuple(rng.sample(range(m), rng.randint(0, 3)))
        T = dress(adj, f, bads, rng.choice([None] + list(range(m))), rng.randint(0, 1), rng.randrange(8), 45)
        v = rng.randrange(m)
        if T.deg(v) > 1: one(T, v, f, bads)
    print(f'{rnd} random larger trees: every start passes')
    # a way v, q1, ..., f with every choice of at most 2 further neighbours at each node:
    # a leaf, a node of degree 3, a bad node.  This is where the long cases 5B, 5C live.
    import itertools
    ext = [e for r in range(3) for e in itertools.combinations_with_replacement('lnb', r)]
    def way_case(exts, pf):
        adj = [[]]; bads = []; prev = 0; sp = [0]
        def add(x): adj.append([x]); adj[x].append(len(adj) - 1); return len(adj) - 1
        for _ in range(len(exts)): prev = add(prev); sp.append(prev)
        for x, e in zip(sp, exts):
            for k in e:
                y = add(x)
                if k == 'n': add(y); add(y)
                if k == 'b': bads.append(y)
        place = rng.choice([None] + list(range(len(adj))))
        one(dress(adj, sp[-1], tuple(bads), place, pf, rng.randrange(64), 45), 0, sp[-1], tuple(bads))
    for d in (1, 2, 3, 4, 5):
        c = 0
        for exts in itertools.product(ext[1:] + [('l',) * 3], *[ext] * (d - 1)):
            if d == 5 and rng.random() > .5: continue
            for pf in (0, 1): way_case(exts, pf); c += 1
        print(f'ways with f at distance {d}: {c} cases, every start passes', flush=True)
    for d in (6, 7, 8):
        for _ in range(rnd // 2):
            e = [rng.choice(ext[1:])] + [rng.choice(ext) if rng.random() < .6 else rng.choice(ext[:3]) for _ in range(d - 1)]
            if rng.random() < .5: e[0] = ('l',); e[1] = (); e[2] = ()
            way_case(e, rng.randint(0, 1))
        print(f'ways with f at distance {d}: {rnd // 2} random cases, every start passes', flush=True)
    # the rarest lines (5C): v with 1 to 3 leaves, then w of degree 2; the large part at every node
    def chain(exts, pf, place):
        adj = [[]]; bads = []; prev = 0; sp = [0]
        def add(x): adj.append([x]); adj[x].append(len(adj) - 1); return len(adj) - 1
        for _ in exts: prev = add(prev); sp.append(prev)
        for x, e in zip(sp, exts):
            for k in e:
                y = add(x)
                if k == 'n': add(y); add(y)
                if k == 'b': bads.append(y)
        if place is None or place < len(adj):
            one(dress(adj, sp[-1], tuple(bads), place, pf, 0, 45), 0, sp[-1], tuple(bads)); return 1
        return 0
    for d in (3, 4, 5, 6):
        c = 0
        for a in (1, 2, 3):
            for rest in itertools.product(ext, repeat=d - 2):
                if d == 6 and (rest[0] or rng.random() < .5): continue
                if d == 5 and rest[0] and rng.random() < .7: continue
                for place in [None] + list(range(13)):
                    for pf in (0, 1): c += chain([('l',) * a, ()] + list(rest), pf, place)
        print(f'chains v, w, ... with f at distance {d}: {c} cases, every start passes', flush=True)
    # control: the test can say no.  Always take the usual start 5U, whatever W is.
    no = 0
    for _ in range(3000):
        T = Tree([[]]); q = [0]
        for x in q:
            if len(q) < 60:
                for _ in range(rng.choice((1, 2, 2, 2)) + (x == 0)): q.append(T.new(x))
        f = next(x for x in q if toward(T, 0)[1][x] == 4); [T.new(f) for _ in range(41)]
        W = {x for x in range(len(T.adj)) if T.deg(x) % 2 == 0}
        w, t = T.adj[0][:2]
        for x in list(W):                       # all of W in the start
            if x not in (0, w, t, f): T.new(x)
        W = {x for x in range(len(T.adj)) if T.deg(x) % 2 == 0}
        u = [x for x in T.adj[w] if x != 0][0]
        try: test(T, 0, f, set(), W, False, {0: 0, f: 1, u: 2}, {w: 0, t: 1}, [])
        except AssertionError: no += 1
    print(f'control: the usual start alone fails in {no} of 3000 trees with all of W next to v'); assert no
    for k, c in sorted(USED.items()): print(f'  {k}: {c}')
