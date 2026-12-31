"""Reader B's own check of no_stars_front_B_31dec.md.  Standard library only, one thread.
Theorem 1: build the numbering from the sentences of the statement and test it from the definition.
Theorem 2: every graceful labelling of every graph with one edge of each length, N <= 9 (trees among them)."""
import itertools, random

def build(K, N):
    """number of each node, and the edge list (nodes are ids, not numbers)"""
    num, E = [], []
    def node(x): num.append(x); return len(num) - 1
    low = lambda i: node(i)
    high = lambda j: node(N - j)
    def star(c, leaves):
        for l in leaves: E.append((c, l))
    u, v = low(0), high(0)
    E.append((u, v))
    star(u, [high(j) for j in range(1, 6)])
    star(v, [low(i) for i in range(6, 12)])
    for k in range(K):
        q = 3 ** k
        for r in range(q):
            star(low(4*q + r), [high(t*q + r) for t in range(8, 20)])
            star(high(7*q + r), [low(t*q + r) for t in [*range(17, 28), 30]])
            E.append((high(20*q + r), low(15*q + r)))
    return num, E

def ok1(K, N, num, E):
    q = 3 ** K
    if len(set(num)) != len(num) or min(num) < 0 or max(num) > N: return False
    places = sorted(N - abs(num[a] - num[b]) for a, b in E)
    want = sorted(list(range(12*q)) + [12*q + j for j in range(1, q, 2)])
    return places == want

def theorem1():
    for K in range(10):
        q = 3 ** K
        sharp = max(17, 52*q//3 - 1)
        for N in {sharp, 20*q, 20*q + 1, 21*q + 7, 100*q}:
            num, E = build(K, N)
            assert ok1(K, N, num, E), (K, N)
            assert len(E) == (25*q - 1)//2 and len(num) == 14*q - 1
        num, E = build(K, sharp - 1)
        assert not ok1(K, sharp - 1, num, E), ('sharp bound not sharp', K)
        print(f'T1 K={K}: {len(num)} nodes, {len(E)} edges, ok at N={sharp}, 20*3^K, larger; fails at N={sharp-1}')
    # controls: moving any one number of the K=2 numbering must break it
    N = 180; num, E = build(2, N)
    for i in range(len(num)):
        bad = list(num); bad[i] = (bad[i] + 1) % (N + 1)
        assert not ok1(2, N, bad, E)
    print('T1 controls: every single-number change at K=2 is rejected')

def phis(m, rng):
    yield from ([min(t, X) for t in range(m + 1)] for X in range(m + 1))
    for _ in range(3):                          # random concave non-decreasing, phi(0) arbitrary
        inc = sorted((rng.randrange(0, 20) for _ in range(m)), reverse=True)
        yield list(itertools.accumulate(inc, initial=rng.randrange(-30, 30)))

def is_tree(N, E):
    p = list(range(N + 1))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in E:
        a, b = f(a), f(b)
        if a == b: return False
        p[a] = b
    return True

def theorem2():
    rng = random.Random(1)
    for N in range(1, 10):
        m = N // 2; F = list(phis(m, rng)); t = [min(x, N - x) for x in range(N + 1)]
        graphs = trees = equal = 0
        for starts in itertools.product(*[range(N - d + 1) for d in range(1, N + 1)]):
            E = [(a, a + d) for d, a in enumerate(starts, 1)]
            graphs += 1; trees += is_tree(N, E)
            deg = [0]*(N + 1)
            for a, b in E: deg[a] += 1; deg[b] += 1
            for f in F:
                lhs = sum((deg[x] - 2)*f[t[x]] for x in range(N + 1))
                assert lhs <= -f[m] - f[0], (N, E, f)
            tight = sum((deg[x] - 2)*t[x] for x in range(N + 1)) == -m
            assert tight == all(2*a <= N <= 2*b for a, b in E)
            equal += tight
        print(f'T2 N={N}: {graphs} labelled graphs ({trees} trees), no violation; equality for phi(t)=t in {equal}')

def controls():
    """phi = t^2 (not concave) and a decreasing phi must be caught somewhere"""
    for name, g in [('convex', lambda t: t*t), ('decreasing', lambda t: -t)]:
        found = None
        for N in range(2, 9):
            t = [min(x, N - x) for x in range(N + 1)]
            for starts in itertools.product(*[range(N - d + 1) for d in range(1, N + 1)]):
                lhs = 0
                for d, a in enumerate(starts, 1): lhs += g(t[a]) + g(t[a + d])
                lhs -= 2*sum(g(x) for x in t)
                if lhs > -g(N//2) - g(0): found = N; break
            if found: break
        assert found; print(f'T2 control, {name} phi: violated at N={found}')

def example():
    N, E = 6, [(0, 6), (0, 5), (1, 5), (1, 4), (2, 4), (3, 4)]
    assert sorted(abs(a - b) for a, b in E) == list(range(1, 7)) and is_tree(N, E)
    deg = [sum(x in e for e in E) for x in range(7)]
    assert [x for x in range(7) if deg[x] >= 3] == [4] and [x for x in range(7) if deg[x] == 1] == [2, 3, 6]
    print('example: branch node at distance', min(4, 2), '; leaves at distances', [min(x, 6 - x) for x in (2, 3, 6)])
    for X in (1, 2, 3):
        print(f'  X={X}: sum =', sum((deg[x] - 2)*min(x, 6 - x, X) for x in range(7)), '<=', -X)

theorem1(); theorem2(); controls(); example()
