#!/usr/bin/env python3
"""notes/zero_piles_linear.md, section 3: the six starts and the choice between them, tried on random trees.
choose() follows the text. test() knows nothing of it: it reads the placed nodes, looks at the edges of the tree, lets the two sites
y and y2 pay (rule of section 3) and demands: deficits 0..LIMIT once each, no place used twice, sum of the numbers on W even
(unless W has a node that is free: outside the start, or the spare s, whose place may be moved by one)."""
import random, sys, collections
LIMIT = 4000
def grow(rng, W_shape, leafy):
    """a tree in which every node outside W has odd degree (many=False), W near v=0."""
    adj = [[]]; want = {}
    def new(p):
        adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    W = set()
    todo = collections.deque([0]); role = {0: 'v'}
    while todo:
        x = todo.popleft(); r = role.get(x)
        inW = (W_shape != 'random' and r in W_shape) or (W_shape == 'random' and rng.random() < .1)
        if x == 0: d = rng.choice([2, 2, 4]) if inW else rng.choice([3, 3, 5])
        elif inW: d = rng.choice([2, 2, 4])
        else:
            pl = leafy if len(adj) > 12 else leafy*.8
            d = 1 if rng.random() < pl else rng.choice([3, 3, 5])
            if r in ('w',) and d == 1: d = 3
        if len(adj) > 400 and not inW: d = 1
        if d % 2 == 0: W.add(x)
        kids = [new(x) for _ in range(d-len(adj[x]))]
        if x == 0: role[kids[0]] = 'w'; role[kids[1]] = 't1'
        if r == 'w': role[kids[0]] = 't2'
        todo.extend(kids)
    return adj, W, {r: x for x, r in role.items()}
def stars(rng):
    """v: a leaf and w. Behind w: stars only (S4), or one node t2 of even degree with stars only (S6)."""
    adj = [[1, 2], [0], [0]]; W = {0, 2}; c = 2
    def new(p): adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    if rng.random() < .5: c = new(2); W.add(c)
    for _ in range(rng.choice([3, 5, 7])):
        b = new(c)
        for _ in range(rng.choice([2, 4, 6])): new(b)
    return adj, W, {'w': 2}
def choose(adj, W, v, w0=None, t10=None, t20=None):
    """returns name, low {place: node}, high {place: node}, side and place of y, side of the spare, spare candidates, free (bool)"""
    nl = lambda x: len(adj[x]) > 1
    other = lambda x, *no: [y for y in adj[x] if y not in no]
    w = w0 if w0 is not None else next(x for x in adj[v] if nl(x))
    big = lambda l: max(l, key=nl)                                    # one that is no leaf, if there is one
    t1 = t10 if t10 is not None else big(other(v, w)); t2 = t20 if t20 is not None else big(other(w, v))
    def out(name, low, high, ys, yp, spare):
        ls = [s for x in low.values() for s in adj[x]]; hs = [s for x in high.values() for s in adj[x]]
        used = set(low.values()) | set(high.values())
        cand = [(i, s) for i, x in (low if spare == 'low' else high).items() for s in adj[x] if s not in used]
        return name, low, high, ys, yp, spare, cand
    S1 = lambda: out('S1', {0: v, 1: t2}, {0: w, 2: t1}, 'high', 1, 'low')
    S2 = lambda: out('S2', {0: v, 2: t2}, {0: w, 1: t1}, 'low', 1, 'high')
    core = {v, w, t1, t2}
    if W - core:
        a = S1(); return a if a[6] else S2()
    R = {k for k, x in (('v', v), ('w', w), ('1', t1), ('2', t2)) if x in W}; R = ''.join(k for k in 'vw12' if k in R)
    if len(adj[t1]) > 1 and (t1 in W and t2 in W or 'w' in R and t1 not in W and '2' not in R and v in W or R == 'vw1' and not S1()[6]):
        r = [x for x in other(t1, v) if nl(x)] or other(t1, v)
        return choose(adj, W, v, t1, w, r[0])                          # exchange w and t1
    if R in ('', 'w', '1', 'w1', 'w2', 'vw1'): a = S1(); assert a[6], R; return a
    if R in ('v', 'v1', '2', 'v2'): a = S2(); assert a[6]; return a
    if R == 'vw':
        for x in other(v, w):
            if nl(x): return choose(adj, W, v, w, x, t2)
        B = [x for x in other(w, v) if nl(x)]
        for b in B:
            for c in other(b, w):
                if nl(c): return out('S3', {0: v, 1: b, 3: other(c, b)[0]}, {0: t1, 1: w, 2: c, 3: other(b, w, c)[0]}, 'low', 2, 'high')
        if len(B) >= 3: return out('S4', {0: v, 1: B[0], 3: B[1]}, {0: t1, 1: w, 2: other(B[0], w)[0]}, 'low', 2, 'high')
        return None
    assert R == 'vw2'
    for x in other(v, w):
        if nl(x): return out('S2', {0: v, 2: t2}, {0: w, 1: x}, 'low', 1, 'high')
    a = S2()
    if a[6]: return a
    C = [x for x in other(t2, w) if nl(x)]
    for r in C:
        for d in other(r, t2):
            if nl(d): return out('S5', {0: v, 1: t2, 2: d, 3: other(r, t2, d)[0]}, {0: t1, 1: w, 2: r, 4: other(d, r)[0]}, 'high', 3, 'low')
    if len(C) >= 3: return out('S6', {0: v, 1: t2, 2: other(C[0], t2)[0]}, {0: t1, 1: w, 2: C[0], 4: C[1]}, 'high', 3, 'low')
    return None
def test(adj, W, v, ans):
    name, low, high, ys, p, spare, cand = ans[:7]
    assert low[0] == v and cand, name
    N = len(adj)-1; i0, s = cand[0]
    ok = 0
    for m in (20, 21, 22, 23):
        L = dict(low); H = dict(high); q = m+p-i0
        (H if spare == 'low' else L)[q] = s
        place = {x: (0, i) for i, x in L.items()}; place.update({x: (1, i) for i, x in H.items()})
        assert len(place) == len(L)+len(H)
        if len(ans) > 7: place[ans[7]] = (0, p) if ys == 'low' else (1, p)      # here y is joined to the start
        defi = [L1+H1 for x, (e, L1) in place.items() if e == 0 for y in adj[x] if y in place for (f, H1) in [place[y]] if f == 1]
        assert all(place[y][0] != place[x][0] for x in place for y in adj[x] if y in place)
        assert len(defi) == len(place)-1                               # connected
        uL = set(L); uH = set(H); ylow, yhigh = (p, m) if ys == 'low' else (m, p)
        assert ylow not in uL and yhigh not in uH; uL.add(ylow); uH.add(yhigh)
        paid = set(defi); assert len(paid) == len(defi)
        D = min(set(range(50))-paid)
        for j in range(D, LIMIT):
            if j == m+p: continue
            k = max(0, (j//1024).bit_length()-1); sc = 1024 << k
            lowpays = (ys == 'low') if j < 1024 else j < 3*sc//2
            if lowpays: o = j-ylow; assert o >= 0 and o not in uH, (name, j, o); uH.add(o)
            else: o = j-yhigh; assert o >= 0 and o not in uL, (name, j, o); uL.add(o)
            assert j not in paid; paid.add(j)
        assert paid >= set(range(LIMIT)), name
        f = {x: (i if e == 0 else N-i) for x, (e, i) in place.items()}
        if W <= set(place): ok += sum(f[x] for x in W) % 2 == 0
        else: ok += 1
    assert ok == 4 or (s in W and ok == 2), (name, ok)
def near(adj, W, Q):
    """Q = v ... g, y, where g has many sites as neighbours: zigzag, with a free shift (notes/zero_middle_repair.md) if the sum is odd"""
    N = len(adj)-1
    def put(k, r):
        L, H = {}, {}
        for i, x in enumerate(Q): (L if i % 2 == 0 else H)[i//2+(k is not None and i >= k and (i-k) % 2 == 0)] = x
        if k is not None: (L if k % 2 == 0 else H)[k//2] = r
        return L, H
    L, H = put(None, None)
    if W <= set(Q) and sum(i//2 if i % 2 == 0 else N-i//2 for i, x in enumerate(Q) if x in W) % 2:
        ks = [(k, r) for k in range(1, len(Q)) for r in adj[Q[k-1]] if r not in Q and sum(Q[i] in W for i in range(k, len(Q), 2)) % 2]
        assert ks, 'free-shift lemma'
        L, H = put(*ks[0])
    y, g = Q[-1], Q[-2]; low = y in L.values(); own, opp = (L, H) if low else (H, L)
    p = next(j for j, x in own.items() if x == y); del own[p]
    used = set(L.values()) | set(H.values()) | {y}; i0 = next(j for j, x in opp.items() if x == g)
    return 'near', L, H, 'low' if low else 'high', p, 'high' if low else 'low', [(i0, s) for s in adj[g] if s not in used], y
def near_tree(rng):
    j = rng.randrange(1, 6); adj = [[]]; Q = [0]; W = set()
    def new(p): adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    for _ in range(j): Q.append(new(Q[-1]))
    for i, x in enumerate(Q[:-1]):
        d = rng.choice([9, 10]) if i == j-1 else rng.choice([2, 2, 3, 4, 5])
        while len(adj[x]) < d:
            c = new(x)
            for _ in range(rng.choice([0, 2])): new(c)
        if d % 2 == 0: W.add(x)
    for _ in range(4): new(Q[-1])
    return adj, W, Q
if __name__ == '__main__':
    rng = random.Random(5); n = int(sys.argv[1]); C = collections.Counter(); small = 0
    import itertools
    shapes = [set(c) for k in range(5) for c in itertools.combinations(['v', 'w', 't1', 't2'], k)]+['random']*3
    for _ in range(n):
        sh = rng.choice(shapes); adj, W, role = grow(rng, sh, rng.choice([.5, .6, .7, .8]))
        if rng.random() < .05: adj, W, role = stars(rng)
        if sum(len(a) > 1 for a in adj) < 9 and len(role) > 1: small += 1; continue
        N = len(adj)-1; assert (N-len(W)-1) % 2 == 0
        ans = choose(adj, W, 0, role['w'])
        if ans is None: C['none'] += 1; print('none', sh, len(adj)); continue
        test(adj, W, 0, ans); C[ans[0]] += 1
    for _ in range(n//4): adj, W, Q = near_tree(rng); test(adj, W, 0, near(adj, W, Q)); C['near'] += 1
    print('starts.py:', n-small+n//4, 'trees,', dict(sorted(C.items())))
