#!/usr/bin/env python3
"""Reader B, midpoint rule. Own check of notes/proofs/midpoint_B.md. Standard library, one thread."""
import itertools, math, sys

def check(ok, what):
    if not ok:
        print("FAIL", what); sys.exit(1)

# 1. Midpoint rule and convex form on every graph with one edge of each length on 0..n-1.
for n in range(2, 11):
    num = trees = 0
    for starts in itertools.product(*(range(n - l) for l in range(1, n))):
        deg = [0] * n
        s4 = 0                                  # 4 * sum s^2, integers
        arcs = [(a, a + l) for l, a in enumerate(starts, 1)]
        for a, b in arcs:
            deg[a] += 1; deg[b] += 1
            s4 += (a + b - (n - 1)) ** 2
        check(2 * s4 == n * (n - 1) + sum((d - 2) * (2 * v - n + 1) ** 2 for v, d in enumerate(deg)), "A")
        if n <= 8:
            for t in range(n):                  # f(x) = max(|x| - t/2, 0), everything doubled
                f = lambda y: max(abs(y) - t, 0)
                check(sum(d * f(2 * v - n + 1) for v, d in enumerate(deg)) >= sum(2 * f(l) for l in range(1, n)), "convex")
        # tree bound: s4 <= (L-1) n (n-1) / 2 for trees with L leaves
        par = list(range(n))
        def find(x):
            while par[x] != x:
                x = par[x]
            return x
        tree = True
        for a, b in arcs:
            x, y = find(a), find(b)
            if x == y:
                tree = False; break
            par[x] = y
        if tree:
            L = deg.count(1); trees += 1
            check(2 * s4 <= (L - 1) * n * (n - 1), "tree spread")
        num += 1
    print("A n=%d: %d arc sets (%d trees), rule holds" % (n, num, trees))

# 2. The counting step: sequences with at most two arcs at each row x and column r, x + r = j.
def walk(m, j, row, col, out):
    s = sum(c == 2 for c in row); u = sum(c == 2 for c in col)
    allowed = [x for x in range(j + 1) if row[x] < 2 and col[j - x] < 2]
    B = sum(row[x] == 2 and col[j - x] == 2 for x in range(j + 1))
    p = j - s - u
    check(p >= 0 and len(allowed) == 1 + p + B, "count formula")
    check((p + B) ** 2 + B * B + 2 * B <= j, "inequality")
    out[j] = max(out[j], len(allowed))
    if j == m:
        return
    for x in allowed:
        row[x] += 1; col[j - x] += 1
        walk(m, j + 1, row, col, out)
        row[x] -= 1; col[j - x] -= 1
M = 13
best = [0] * (M + 1)
walk(M, 0, [0] * (M + 1), [0] * (M + 1), best)
check(all(best[j] == 1 + math.isqrt(j) for j in range(M + 1)), "maximum")
print("B all states j<=%d: allowed = 1+p+B, (p+B)^2+B^2+2B <= j, largest allowed = 1+floor(sqrt j)" % M)

# 3. Path counts by own search, against the two bounds.
def lnP(n): return sum(math.log(1 + math.isqrt(j)) for j in range(n - 1))
def lnU(n): return math.log(2) + (n - 1) * (0.5 + math.log(1 + 0.5 * math.sqrt(math.pi * n)))
def paths(n):
    deg = [0] * n; par = list(range(n)); total = 0
    def find(x):
        while par[x] != x:
            x = par[x]
        return x
    def go(l):
        nonlocal total
        if l == 0:
            total += 1; return
        for a in range(n - l):
            b = a + l
            if deg[a] < 2 and deg[b] < 2:
                x, y = find(a), find(b)
                if x != y:
                    par[x] = y; deg[a] += 1; deg[b] += 1
                    go(l - 1)
                    par[x] = x; deg[a] -= 1; deg[b] -= 1
    go(n - 1)
    return 2 * total
known = [2, 4, 4, 8, 24, 32, 40, 120, 296, 648, 1328, 3200]   # n = 2..13
for n in range(2, 14):
    g = paths(n)
    check(g == known[n - 2], "path count")
    check(math.log(g) <= math.log(2) + lnP(n) + 1e-9 <= lnU(n) + 1e-9, "bounds")
print("B path counts n=2..13 match and are <= 2P(n) <= U(n)")

# 4. The inner sum, both parities.
for n in list(range(2, 2001)) + [10 ** 4, 10 ** 6]:
    top = int(12 * math.sqrt(n)) + 2
    for parity in (0, 1):
        tot = sum(math.exp(-k * k / n) * (1 if k == 0 else 2) for k in range(parity, top, 2))
        check(tot <= 1 + 0.5 * math.sqrt(math.pi * n), "inner sum")
print("B inner sum <= 1+sqrt(pi n)/2, n<=2000, 1e4, 1e6")

# 5. Part C thresholds: least k with k! > P(n), and with k! > U(n).
for n in (100, 1000, 10 ** 6):
    for name, f in (("P", lnP), ("U", lnU)):
        bound = f(n)
        k = 1
        lf = 0.0
        while lf <= bound:
            k += 1; lf += math.log(k)
        print("C n=%d %s: k=%d (margin %.2f, %.2f below)" % (n, name, k, lf - bound, bound - (lf - math.log(k))))

# 6. Worked example: caterpillar, 7 nodes, pile of 4 leaves.
n = 7
edges = [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5), (2, 6)]
cnt = sum(sorted(abs(p[a] - p[b]) for a, b in edges) == list(range(1, n))
          for p in itertools.permutations(range(n)))
print("example: N=%d, path N=%d, P=%d, 4!=%d" % (cnt, paths(n), round(math.exp(lnP(n))), 24))
lab = (1, 2, 0, 3, 4, 5, 6)   # node i -> number
arcs = sorted(sorted((lab[a], lab[b])) for a, b in edges)
check(sorted(b - a for a, b in arcs) == list(range(1, n)), "example graceful")
deg = [sum(v in e for e in arcs) for v in range(n)]
print("example arcs", arcs, "degrees", deg, "4*sum s^2 =", sum((a + b - 6) ** 2 for a, b in arcs))
print("ALL CHECKS PASSED")
