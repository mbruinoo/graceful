"""Shared by route_b.py and route_c.py: sites, and the final test from the edges (theoremM_B.md, section 3)."""

def parity_sum(T, pos):
    N = len(T.adj) - 1
    return sum(a if s == 'L' else N - a for x, (s, a) in pos.items() if len(T.adj[x]) % 2 == 0) % 2

def close(T, start, chosen):
    """the closure: start first, then the chosen nodes one by one, each followed by the forced ones.
    Returns the ordinary sites in order, as (node, was it chosen)."""
    sites = set(); order = []; cnt = {}
    def put(x, c, st):
        if x in sites: return
        sites.add(x)
        if not st: order.append((x, c))
        todo.extend(T.adj[x])
        for y in T.adj[x]: cnt[y] = cnt.get(y, 0) + 1
    def force():
        while todo:
            y = todo.pop()
            if y not in sites and cnt[y] >= 2: put(y, False, False)
    todo = []
    for x in start: put(x, True, True)
    force()
    for x in chosen: put(x, True, False); force()
    for x in range(len(T.adj)):
        if x not in sites: assert cnt.get(x, 0) <= 1, 'a node that is no site has two sites beside it'
    return order

def number(T, pos, order, X, step, kappa, flip=None, first=0):
    """ordinary sites get the first multiple of step (local) with new lengths and new prepaid places;
    the site flip gets a multiple + kappa.  Returns the prepaid places."""
    place = lambda p, q: p[1] + q[1]
    lens, pre = set(), set(); used = {a for s, a in pos.values() if s == 'L'}; worst = 0
    low = {x for x in pos if pos[x][0] == 'L'}
    for x in low:
        for y in T.adj[x]:
            if y in low and x < y:
                d = abs(pos[x][1] - pos[y][1]); assert d not in lens; lens.add(d)
    for i, (x, c) in enumerate(order):
        k = 0 if i or first == 0 else first
        while True:
            a = X + k * step + (kappa if x == flip else 0); k += 1
            if a in used: continue
            l, p = [], []
            for y in T.adj[x]:
                if y in pos:
                    (l if pos[y][0] == 'L' else p).append(abs(a - pos[y][1]) if pos[y][0] == 'L' else a + pos[y][1])
            if 0 in l or len(set(l)) < len(l) or len(set(p)) < len(p) or set(l) & lens or set(p) & pre: continue
            break
        pos[x] = ('L', a); used.add(a); lens |= set(l); pre |= set(p); worst = max(worst, k / (i + 1))
    return pre, worst

def check(T, pos, X, Y, sites, even):
    """items 1, 2, 5, 7' of Lemma O2', from the edges only"""
    S = X + Y; L, R = {}, {}
    for x, (s, a) in pos.items():
        D = L if s == 'L' else R; assert a >= 0 and a not in D, 'number used twice'; D[a] = x
    N = len(T.adj) - 1
    assert not {N - b for b in R} & set(L)
    assert all(a in L for a in range(X)) and all(b in R for b in range(Y)), 'an end is not filled'
    assert X in L, 'local number 0 unused'
    paid, lens = set(), set()
    for x in pos:
        for y in T.adj[x]:
            if y in pos and x < y:
                (s, a), (t, b) = pos[x], pos[y]
                assert (s, t) != ('R', 'R'), 'two high nodes joined'
                if s != t:
                    assert a + b not in paid, f'place {a+b} paid twice'; paid.add(a + b)
                else:
                    assert x in sites and y in sites, 'low edge that does not join sites'
                    d = abs(a - b); assert d not in lens and 0 < d < S; lens.add(d)
    assert paid == set(range(S)), ('places', S, sorted(set(range(S)) ^ paid)[:5])
    if even: assert parity_sum(T, pos) == 0, 'odd sum'
    return L, R
