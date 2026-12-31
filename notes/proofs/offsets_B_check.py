#!/usr/bin/env python3
"""Reader B's check for offsets_B_31dec.md.  Standard library only, one thread.

Part 1: every graceful tree on the numbers 0..N, built by choosing one edge
(i, i+l) for each length l and keeping the choices with no cycle.  This lists
every graceful labelling of every tree with N edges (as an edge set).
"""
import math, random

def graceful_trees(N):
    par = list(range(N + 1))
    edges = []
    def find(x):
        while par[x] != x:
            x = par[x]
        return x
    def rec(l):
        if l == 0:
            yield edges
            return
        for i in range(N - l + 1):
            a, b = find(i), find(i + l)
            if a != b:
                par[a] = b
                edges.append((i, i + l))
                yield from rec(l - 1)
                edges.pop()
                par[a] = a
    yield from rec(N)

def sides(N, edges):
    deg = [0] * (N + 1)
    for x, y in edges:
        deg[x] += 1
        deg[y] += 1
    S = sum((x + y - N) ** 2 for x, y in edges)
    lhs4 = 4 * sum((2 - deg[v]) * v * (N - v) for v in range(N + 1))
    return deg, S, lhs4, N * (N - 1) + 2 * S

for N in range(1, 11):
    count = bad1 = bad2 = bad3 = 0
    pathmax = 0
    for E in graceful_trees(N):
        deg, S, l4, r4 = sides(N, E)
        L = deg.count(1)
        count += 1
        bad1 += l4 != r4
        bad2 += 2 * S > L * N * N - N * (N - 1)
        for t in range(1, N + 1):
            bad3 += sum(abs(x + y - N) > t for x, y in E) * 2 * t * t > L * N * N
        if L == 2:
            pathmax = max(pathmax, S)
    print(f"N={N}: {count} graceful edge sets; identity failures {bad1}, "
          f"bound failures {bad2}, tail failures {bad3}; "
          f"largest S on a path {pathmax} (bound {N*(N+1)//2})")

# control: random trees numbered at random must break the identity
random.seed(1)
tried = broke = 0
while tried < 20000:
    N = 8
    v = list(range(N + 1)); random.shuffle(v)
    E = [(v[i], v[random.randrange(i)]) for i in range(1, N + 1)]
    if len({abs(x - y) for x, y in E}) == N:
        continue
    tried += 1
    _, _, l4, r4 = sides(N, E)
    broke += l4 != r4
print(f"control: identity fails on {broke} of {tried} non-graceful numberings")

# Part 2: the pair count of the corollary
worst = 0.0
for N in range(1, 201):
    for t in (0, 0.5, 1, 2.7, 5, 13, 40, N):
        c = sum(abs(u + v - N) <= t for u in range(N + 1) for v in range(u + 1, N + 1))
        worst = max(worst, c / ((2 * t + 1) * (N + 1)))
print(f"pair count / ((2t+1)(N+1)), largest value: {worst:.3f} (must be <= 1)")
for C in (0.1, 0.5, 1, 3, 10, 100):
    c = min(1 / (512 * C * C), 2 / (4 * C + 1))
    for N in range(1, 100000, 7):
        need = 2 if N < 4 * C else max(2, N / (256 * C * C))
        assert c * (N + 1) <= need + 1e-9
print("corollary: final constant c consistent on a grid")

# Part 3: the cone law
def law(lam):
    k = 2 * lam / 5
    D = math.log((0.5 + k) / (0.5 - k)) / (2 * k)
    a = (1 + (2 * lam - 1) * (D - 1)) / (2 * D)
    return k, D, a

def mean(f, lo, hi, k, M=2000):
    """(1/2k) * integral of f over [lo,hi], Simpson"""
    h = (hi - lo) / M
    s = f(lo) + f(hi) + sum((4 if i % 2 else 2) * f(lo + i * h) for i in range(1, M))
    return s * h / 3 / (2 * k)

err = 0.0
for j in range(1, 501):
    lam = j / 1000
    k, D, a = law(lam)
    lo, hi = 0.5 - k, 0.5 + k
    p = lambda th: a + 0.5 - th
    c = (1 - lam) * (D - 1)
    out = mean(lambda t: p(t) / t, lo, hi, k, 200)
    leaf = mean(lambda t: p(1 - t) / t, lo, hi, k, 200)
    inner = mean(lambda t: (1 - 2 * a) / t, lo, hi, k, 200)
    err = max(err, abs(out - lam * (D - 1)), abs(leaf - (1 - c)), abs(inner - 2 * c))
    assert 0.415 * lam <= a <= lam / 2 and p(hi) > 0 and 1 - 2 * a >= 0.5 and 0 < c < 1
    assert 2 <= D <= 2 + 0.48 * lam * lam
    assert abs((lam - 2 * a) - (D - 2) * (1 - lam) / D) < 1e-12
print(f"cone law, 500 values of lambda: signs hold; largest density error {err:.2e}")

# whole numbers: one edge per place z, low end at theta*z, theta spread evenly
for lam in (0.5, 0.1):
    k, D, a = law(lam)
    N = 4000
    low, high = int(0.1 * N), int((0.5 - k) * N) - 50
    M = 400
    tot = out = 0.0
    for z in range(1, N + 1):
        for i in range(M):
            th = 0.5 - k + 2 * k * (i + 0.5) / M
            if low <= th * z < high:
                tot += 1 / M
                out += (a + 0.5 - th) / M
    print(f"lambda={lam}: whole numbers {low}..{high}: edges {tot/(high-low):.4f} (D={D:.4f}), "
          f"leaf edges leaving {out/(high-low):.4f} (lambda(D-1)={lam*(D-1):.4f})")

k, D, a = law(0.5)
p = lambda th: a + 0.5 - th
print("lambda=1/2, number N/2: edges %.3f, leaf edges leaving %.3f; "
      "below the middle %.3f and %.3f; leaf share of all edges %.3f" % (
      2 * mean(lambda t: 1 / t, 0.5, 0.5 + k, k),
      2 * mean(lambda t: p(t) / t, 0.5, 0.5 + k, k), D, 0.5 * (D - 1), 2 * a))
