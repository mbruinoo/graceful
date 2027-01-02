#!/usr/bin/env python3
"""Route C of Lemma O2' on whole trees: the long way Q from v, the free shift, and prepaid places
TOGETHER (ordinary sites beside high start sites).  Tested from the edges by common.check.

The tree: Q = q0 .. q_(2l-1), side branches on it, then one long spine of nodes of degree 3 that
holds the far paths and the fillers.  W (even degree) is a set of Q-nodes (kind 'in'), plus t ('in-t'),
or has a node elsewhere ('out').
usage: route_c.py"""
import random, sys, time
from common import close, number, check, parity_sum
STEP, LAM = 24, 2                      # toy values of Lambda', Lambda

class Tree:
    def __init__(s): s.adj = [[]]
    def new(s, x): i = len(s.adj); s.adj.append([x]); s.adj[x].append(i); return i

def build(l, tt, evens, kind, rng, sites):
    """evens: indices on Q of even degree"""
    T = Tree(); Q = [0]
    for _ in range(2 * l - 1): Q.append(T.new(Q[-1]))
    spine = [T.new(Q[-1])]
    need = 12 * l + tt * (l + 14) + 200 * 12
    for _ in range(need - 12 * l + 400): spine.append(T.new(spine[-1]))
    for x in spine: T.new(x)
    T.new(spine[-1])
    kids = {}
    for i, q in enumerate(Q):
        inner = 1 if i == 0 else 2
        want = rng.choice((2, 2, 4)) if i in evens else rng.choice((3, 3, 3, 5))
        kids[i] = [T.new(q) for _ in range(want - inner)]
    # some side branches grow: degree 3, children again of degree 3
    for i in kids:
        for c in kids[i]:
            if i < 60 or rng.random() < .05:
                if rng.random() < .6:
                    for _ in range(2):
                        d = T.new(c)
                        if rng.random() < .5: T.new(d); T.new(d)
    t = kids[0][0]
    if kind == 'in-t':
        T.new(t)                                            # t gets even degree (2 or 4)
    far = None
    if kind == 'out':
        far = spine[20]; T.new(far)
    return T, Q, kids, t, spine, far

def choose_k(T, Q, evens):
    """the free-shift lemma; 0 if the sum is even already"""
    N = len(T.adj) - 1
    if sum(k // 2 if k % 2 == 0 else N - k // 2 for k in evens) % 2 == 0: return 0
    for k in range(1, max(evens) + 1):
        if sum(1 for j in evens if j >= k and (j - k) % 2 == 0) % 2 and (k == 1 or len(T.adj[Q[k - 1]]) > 2): return k
    raise AssertionError('free-shift lemma fails')

def place(first, r, k, paths, spares_Q, spares_far, pre, X, l, inside, t, fillers, rng, fixed):
    """the placement.  Returns pos, Y, separate payments [(h, u, number, parent, spare)]"""
    L, R = {}, {}; sep = []; fixed = list(fixed)
    fillers = iter(fillers)
    num = {}
    for i, q in enumerate(first):
        side, a = (L, i // 2) if i % 2 == 0 else (R, i // 2)
        if k and i >= k and (i - k) % 2 == 0: a += 1
        side[a] = q
    if k: (L if k % 2 == 0 else R)[k // 2] = r
    x, y = len(L) - 1, len(R)
    usedspare = set()
    def pay(h):
        if not inside and not sep:                              # v itself, with t
            assert h == l - 1; u, p, s = 0, first[0], t
        elif fixed: h0, u, _, p, s = fixed.pop(0); assert h0 == h
        else:
            pool = spares_Q if inside and h < 12 * l else spares_far
            c = [(u, p, s) for u, p, s in pool(L) if 10 * u <= 3 * h and s not in usedspare
                 and all(abs(h - u - z[2]) >= LAM for z in sep) and h - u not in R]
            assert c, ('no spare at place', h); u, p, s = rng.choice(c[:40] + c[-40:])
        assert L[u] == p and h - u not in R and h - u >= y
        R[h - u] = s; usedspare.add(s); sep.append((h, u, h - u, p, s))
    for path in paths:
        for j, q in enumerate(path):
            if j % 2 == 0:
                if x == X - 1: return L, R, y - 1, sep
                while x + y in pre:
                    L[x + 1] = next(fillers); x += 1
                    if x == X - 1: return L, R, y - 1, sep
                if j == 0: pay(x + y)
                L[x + 1] = q; x += 1
            else:
                while True:
                    if y in R:
                        if x + y not in pre: pay(x + y)
                        y += 1
                    elif x + y in pre: R[y] = next(fillers); y += 1
                    else: break
                R[y] = q; y += 1
    raise AssertionError('not enough paths')

def run(l, tt, evens, kind, rng, sites=60):
    T, Q, kids, t, spine, far = build(l, tt, set(evens), kind, rng, sites)
    X = (l // 2) * tt; inside = kind != 'out'
    deg = lambda x: len(T.adj[x])
    assert {x for x in range(len(T.adj)) if deg(x) % 2 == 0} == {Q[i] for i in evens} | ({t} if kind == 'in-t' else set()) | ({far} if far else set())
    pos0 = 1700; paths = []; p = pos0
    while p + l + 14 < len(spine): paths.append(spine[p:p + l]); p += l + 12
    leafof = lambda x: next(y for y in T.adj[x] if deg(y) == 1)
    fillers = [spine[i] for i in range(100, 1600, 12)]
    k, r = 0, None
    if kind == 'in': k = choose_k(T, Q, set(evens))
    if k: r = t if k == 1 else kids[k - 1][0]
    first = Q if inside else Q[:l]
    m = max(evens) if evens else 0
    idx = {q: i for i, q in enumerate(Q)}
    sq = lambda L: [(u, L[u], kids[idx[L[u]]][0]) for u in range(m // 2, l + 2) if u in L and L[u] in idx and idx[L[u]] > m and idx[L[u]] < 2 * l - 1]
    good = {q: leafof(q) for P in paths for q in P[0:l // 20:2]}
    def sf(L):
        out = sf.c
        for u in range(sf.top, len(L) + 5):
            if u not in L: break
            if L[u] in good: out.append((u, L[u], good[L[u]]))
            sf.top = u + 1
        return out
    def fresh(): sf.c, sf.top = [], 0
    fresh()
    # the start: the same placement without prepaid places tells which spares of Q pay below 12 l
    L0, R0, _, sep0 = place(first, r, k, paths, sq, sf, set(), X, l, inside, t, fillers, rng, [])
    fix = [z for z in sep0 if z[0] < 12 * l] if inside else []
    start = list(first) + ([r] if k else []) + [z[4] for z in fix] + ([t] if not inside else [])
    pos = {}
    for D, s in ((L0, 'L'), (R0, 'R')):
        for a, x in D.items():
            if x in set(start): pos[x] = (s, a)
    assert len(pos) == len(set(start))
    # E: nodes beside the start (many beside high ones), nodes two steps away, a few on the spine
    st = set(start); near = [y for x in start for y in T.adj[x] if y not in st]
    high = [y for x in start if pos[x][0] == 'R' for y in T.adj[x] if y not in st]
    two = [z for y in near for z in T.adj[y] if z not in st]
    E = rng.sample(high, min(sites, len(high))) + rng.sample(near, min(sites // 3, len(near))) + rng.sample(two, min(sites // 3, len(two))) + [spine[i] for i in (5, 9, 40)]
    if kind == 'in-t': E.append(t)
    if far: E.append(far)
    rng.shuffle(E); E = list(dict.fromkeys(E))
    spineset = set(spine[90:]); assert not spineset & set(E)
    flip = None
    order = close(T, start, E)
    trial = dict(pos); pre, worst = number(T, trial, order, X, STEP, 21)
    if parity_sum(T, trial):
        assert kind != 'in', 'free shift left an odd sum'
        flip = t if kind == 'in-t' else far; trial = dict(pos); pre, worst = number(T, trial, order, X, STEP, 21, flip)
    pos = trial; sitesset = set(pos)
    fresh()
    L, R, Y, sep = place(first, r, k, paths, sq, sf, pre, X, l, inside, t, fillers, rng, fix)
    for D, s in ((L, 'L'), (R, 'R')):
        for a, x in D.items():
            if x in pos: assert pos[x] == (s, a), 'the start moved'
            pos[x] = (s, a)
    assert min(pre, default=X) >= X > 12 * l
    LL, RR = check(T, pos, X, Y, sitesset, True)
    for n, z in enumerate(sep, 1):
        if z[0] >= l: assert n - 1 <= 4 * z[0] / l, 'too many separate payments'
    ahead = sorted(b for b in RR if b > Y)
    assert all(ahead[i + 1] - ahead[i] >= LAM for i in range(len(ahead) - 1))
    return len(T.adj), len(pre), len(sep), k, worst

if __name__ == '__main__':
    rng = random.Random(11); t0 = time.time()
    small = []                                            # smallest m first
    l = 1280; tt = 44
    import itertools
    for m in range(0, 7):
        for c in itertools.product((0, 1), repeat=m):
            if m < 5 or rng.random() < .25: small.append([i for i in range(m) if c[i]] + [m])
    small.insert(0, [])
    big = [list(range(m + 1)) for m in (9, 10, 13, 14, 17, 18, 21, 22, 23, 100)]
    big += [sorted(rng.sample(range(l), rng.randint(1, 30))) for _ in range(12)] + [[l - 1], [l - 2, l - 1], list(range(l))]
    tot = {}
    for kind, cases in (('in', small + big), ('in-t', small[:20] + big[:12]), ('out', small[:20] + big[:12])):
        pr = se = ks = 0; w = 0
        for ev in cases:
            n, a, b, k, worst = run(l, tt, ev, kind, rng); pr += a; se = max(se, b); ks += k > 0; w = max(w, worst)
        print(f'{kind:5s}: {len(cases)} trees of about {n} nodes pass; {pr} prepaid places in all, free shift in {ks}, '
              f'at most {se} separate payments, j-th site at most {w:.1f} j steps  ({time.time()-t0:.0f} s)', flush=True)
