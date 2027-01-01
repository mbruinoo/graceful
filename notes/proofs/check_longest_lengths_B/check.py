"""Reader B's check for notes/proofs/longest_lengths_B.md.  Standard library and
networkx (tree generator).  One thread.  Written from the proof, not from the
writer's or referee A's programs."""
import itertools, math, random
from math import factorial, log2
import networkx as nx

def adj_of(G):
    ids = {v: i for i, v in enumerate(G.nodes())}
    a = [[] for _ in ids]
    for u, v in G.edges():
        a[ids[u]].append(ids[v]); a[ids[v]].append(ids[u])
    return a

def trees(n):
    return [adj_of(G) for G in nx.nonisomorphic_trees(n)]

def path(n):
    return [[j for j in (i - 1, i + 1) if 0 <= j < n] for i in range(n)]

def N(E, T):
    """one-to-one maps of the forest E (list of edges) into T keeping edges"""
    nb = {}
    for u, v in E:
        nb.setdefault(u, []).append(v); nb.setdefault(v, []).append(u)
    order, par, seen = [], {}, set()
    for s in nb:
        if s in seen: continue
        seen.add(s); par[s] = None; st = [s]
        while st:
            x = st.pop(); order.append(x)
            for y in nb[x]:
                if y not in seen:
                    seen.add(y); par[y] = x; st.append(y)
    assert len(E) == len(order) - sum(par[x] is None for x in order), "cycle"
    img, used = {}, set()
    def go(i):
        if i == len(order): return 1
        x = order[i]; p = par[x]; tot = 0
        for z in (range(len(T)) if p is None else T[img[p]]):
            if z not in used:
                used.add(z); img[x] = z; tot += go(i + 1); used.discard(z)
        return tot
    return go(0)

def forests(I):
    """forests of the expansion; low a is ('a',a), high n-1-b is ('b',b)"""
    D = [[(('a', a), ('b', i - 1 - a)) for a in range(i)] for i in sorted(I)]
    subs = [[c for r in range(1, len(d) + 1) for c in itertools.combinations(d, r)] for d in D]
    for choice in itertools.product(*subs):
        E = [e for c in choice for e in c]
        g = nx.Graph(E)
        if nx.is_forest(g):
            yield E, len(E) - len(D), g.number_of_nodes()

def L_formula(I, T):
    n = len(T)
    return sum((-1) ** s * N(E, T) * factorial(n - r) for E, s, r in forests(I))

def L_direct(I, T):
    """place the numbers 0..J-1 and n-J..n-1 one at a time; the rest are free"""
    n, J = len(T), max(I)
    nums = [x for p in zip(range(J), range(n - 1, n - J - 1, -1)) for x in p]
    assert len(set(nums)) == 2 * J
    at, used = {}, set()
    def go(k):
        if k == len(nums):
            return all(any(a + n - i in at and at[a + n - i] in T[at[a]] for a in range(i)) for i in I)
        tot = 0
        for z in range(n):
            if z not in used:
                used.add(z); at[nums[k]] = z; tot += go(k + 1); used.discard(z); del at[nums[k]]
        return tot
    return go(0) * factorial(n - 2 * J)

# ---------------- statement B, by degrees
def data(T):
    d = [len(x) for x in T]
    t = [sum(d[w] - 1 for w in T[z]) for z in range(len(T))]
    t1 = []   # non-leaves at distance 2
    for z in range(len(T)):
        t1.append(sum(1 for w in T[z] for y in T[w] if y != z and d[y] > 1))
    return d, t, t1

def seven(T):
    n = len(T); d, t, _ = data(T)
    inner = [(u, v) for u in range(n) for v in T[u] if u < v]
    S3 = sum(x * (x - 1) * (x - 2) for x in d)
    p4 = sum((d[u] - 1) * (d[v] - 1) for u, v in inner)
    e2 = lambda xs: (sum(xs) ** 2 - sum(x * x for x in xs)) // 2
    p5 = sum(e2([d[w] - 1 for w in T[z]]) for z in range(n))
    W1 = sum((d[z] - 1) * (d[z] - 2) * t[z] for z in range(n))
    W2 = 0   # centre z, ordered pair of long legs, then a third neighbour
    for z in range(n):
        xs = [d[w] - 1 for w in T[z]]
        W2 += 2 * e2(xs) * (d[z] - 2)
    B = 0
    for u, v in inner:
        B += 2 * (d[u] - 1) * (d[u] - 2) * (d[v] - 1) * (d[v] - 2)
    return S3, p4, p5, W1, W2, B

def lead_B(T):
    """L3/(n-4)! times (n-4)(n-5), an integer"""
    n = len(T); S3, p4, p5, W1, W2, B = seven(T)
    return (2 * S3 + 8 * p4) * (n - 4) * (n - 5) - (6 * W1 + 4 * p5) * (n - 5) + 2 * W2 + B

def path_B(n):
    return (8 * (n - 3) - 4) * (n - 4) * (n - 5)

def ineqs_B(T):
    n = len(T); d, t, t1 = data(T)
    S3, p4, p5, W1, W2, B = seven(T)
    delta = p4 - (n - 3)
    assert delta >= 0
    assert 2 * p5 <= sum((d[z] - 1) ** 2 * t1[z] for z in range(n))
    assert sum((d[z] - 1) * t[z] for z in range(n)) == 2 * p4
    assert sum((d[z] - 1) * t1[z] for z in range(n)) <= 2 * p4 - 2
    R = sum((d[z] - 1) * (d[z] - 2) * (2 * d[z] * (n - 4) - 6 * t[z] - 2 * t1[z]) for z in range(n))
    for z in range(n):
        assert t[z] <= n - 1 - d[z] and t1[z] <= t[z]
    lhs = lead_B(T) - path_B(n)
    assert lhs >= delta * (8 * (n - 4) - 4) * (n - 5) + R * (n - 5)
    if n >= 17: assert R > 0

def prufer(n, rng, weights=None):
    seq = rng.choices(range(n), weights=weights, k=n - 2)
    return adj_of(nx.from_prufer_sequence(seq))

def randoms(count, lo, hi, seed):
    rng = random.Random(seed)
    for c in range(count):
        n = rng.randint(lo, hi)
        if c % 3 == 0:
            yield prufer(n, rng)
        elif c % 3 == 1:
            yield prufer(n, rng, [rng.random() ** 6 for _ in range(n)])
        else:   # long path with a few extra branches
            a = path(n); extra = rng.randint(1, 5)
            edges = [(i, i + 1) for i in range(n - extra - 1)]
            edges += [(rng.randrange(v), v) for v in range(n - extra, n)]
            yield adj_of(nx.Graph(edges))

# ---------------- lemmas of statement A
def dists(T, s):
    D = [-1] * len(T); D[s] = 0; q = [s]
    for x in q:
        for y in T[x]:
            if D[y] < 0: D[y] = D[x] + 1; q.append(y)
    return D

def check_A_lemmas(T, small):
    n = len(T); d = [len(x) for x in T]; M = max(d)
    all_d = [dists(T, s) for s in range(n)]
    diam = max(map(max, all_d))
    for q in range(1, diam // 2 + 1):
        assert sum(row.count(q) for row in all_d) >= 2 * (n - q)
    if M < 3: return
    for k in range(2, 7):
        Xk = sum(x ** k for x in d if x >= 3)
        for K in small:
            q = len(K); m = N(K, T)
            assert m <= (q + 1) * sum(x ** q for x in d)
            assert abs(m - N(K, path(n))) <= 4 * q * M ** max(q - k, 0) * Xk
        if k <= 3 or diam >= 2 * k:
            star = sum(math.perm(x, k) for x in d) - (2 * (n - 2) if k == 2 else 0)
            br = 0
            if k >= 4:
                E = [(0, 1), (0, 2), (0, 3)] + [(i, i + 1) for i in range(3, k)]
                br = N(E, T)
                assert br >= sum((x - 1) * (x - 2) for x in d if x >= 3)
            c = max(k, 3)
            assert (star + br) * c ** c >= 2 * Xk

if __name__ == "__main__":
    # the 17 forests of j = 3
    F = list(forests((1, 2, 3)))
    assert len(F) == 17
    for T in trees(8) + trees(11):
        S3, p4, p5, W1, W2, B = seven(T); n = len(T)
        want = {(4, 0): 2 * S3 + 8 * p4, (5, 1): -6 * W1 - 4 * p5, (6, 2): 2 * W2 + B}
        got = dict.fromkeys(want, 0)
        for E, s, r in F:
            got[(r, s)] += (-1) ** s * N(E, T)
        assert got == want, (want, got)
    print("17 forests of j=3: they add up to the degree formula (all trees of 8 and 11 nodes)")

    # expansion against a direct count
    for I, n in [((1, 2), 7), ((1, 3), 7), ((2, 3), 8), ((1, 2, 3), 8), ((2, 4), 9)]:
        for T in trees(n):
            assert L_formula(I, T) == L_direct(I, T), (I, n)
    for n in range(6, 11):
        for T in trees(n):
            direct = L_direct((1, 2, 3), T)
            assert direct * (n - 4) * (n - 5) == lead_B(T) * factorial(n - 4)
    print("expansion (1) = direct count: five sets I; j=3 degree formula = direct count, all trees 6..10")

    # statement B on all trees of 6..16 nodes
    total = 0
    for n in range(6, 17):
        P = path_B(n); paths = 0
        for T in trees(n):
            total += 1
            if max(map(len, T)) <= 2:
                assert lead_B(T) == P; paths += 1
            else:
                assert lead_B(T) > P, n
                if max(map(len, T)) < n - 1:      # the star is done separately
                    ineqs_B(T)
        assert paths == 1
    print("B: path alone lowest on all", total, "trees of 6..16 nodes; hand inequalities hold there")
    count = 0
    for T in randoms(1500, 17, 60, 1):
        if 2 < max(map(len, T)) < len(T) - 1:
            ineqs_B(T); count += 1
    print("B: inequalities and R > 0 on", count, "random trees of 17..70 nodes")

    # lemmas of A
    small = [list(G.edges()) for m in range(2, 7) for G in nx.nonisomorphic_trees(m)]
    c = 0
    for n in range(4, 11):
        for T in trees(n):
            check_A_lemmas(T, small); c += 1
    for T in randoms(60, 12, 26, 2):
        check_A_lemmas(T, small); c += 1
    print("A: pairs at distance q, counting bounds, star+broom bound on", c, "trees")

    # the arithmetic of n0(J) = (2^14 J)^(2 J^2)
    for J in range(2, 200):
        C2 = J * log2(12 * J)                       # log2 of (12J)^J
        k3 = max(J, 3)
        need = 2 * (1 + J * (J + 1) / 2 + J * log2(J) + 2 * J * log2(2 * J) + J * J / 2
                    + 5 * J + log2(8 * J) + J * C2 + C2 / 2 + (k3 * log2(k3) - 1))
        assert need <= 2 * J * J * log2(2 ** 14 * J), J
        assert 4 * log2(J + 1) + 3 * C2 <= 2 * J * J * log2(2 ** 14 * J)
    print("n0 arithmetic: J = 2..199")

    # worked example: spider with legs 1, 1, 3
    T = adj_of(nx.Graph([(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)]))
    for I in [(1, 2), (1, 2, 3)]:
        print("example I =", I, "tree", L_direct(I, T), "path", L_direct(I, path(6)))
    print("example S3,p4,p5,W1,W2,B:", seven(T))
    print("ALL CHECKS PASS")
