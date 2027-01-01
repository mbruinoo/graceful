#!/usr/bin/env python3
"""Referee A, own program. U(n) against path counts, the thresholds of C, the inner sum of B.
Optional argument: the OEIS b-file of A006967 (not kept in the repository).
Own path counts (longest length first) are made for n <= 15 either way."""
import sys, math
from math import lgamma, log, sqrt, pi, exp

def lnU(n):
    return log(2) + (n - 1) * (0.5 + log(1 + 0.5 * sqrt(pi * n)))

def path_count(n):
    """arc sets that are a single path, by placing lengths n-1, n-2, ..., 1; also the
    largest number of ways to place the next length, after j arcs."""
    deg = [0] * n
    par = list(range(n))
    maxext = [0] * n
    def find(a):
        while par[a] != a:
            a = par[a]
        return a
    def rec(l):
        if l == 0:
            return 1
        tot = 0
        ways = 0
        for x in range(n - l):
            y = x + l
            if deg[x] < 2 and deg[y] < 2:
                a, b = find(x), find(y)
                if a != b:
                    ways += 1
                    par[a] = b; deg[x] += 1; deg[y] += 1
                    tot += rec(l - 1)
                    par[a] = a; deg[x] -= 1; deg[y] -= 1
        j = n - 1 - l
        maxext[j] = max(maxext[j], ways)
        return tot
    return 2 * rec(n - 1), maxext

own = {}
for n in range(2, 16):
    own[n], me = path_count(n)
    over = [j for j in range(n - 1) if me[j] > 1 + math.isqrt(j)]
    print(f"n={n} N(path)={own[n]} U={exp(lnU(n)):.3g} easy=2(n-1)!={2*math.factorial(n-1)} "
          f"levels with more than 1+floor(sqrt j) ways: {over}")

# inner sum of B: both parities, lambda = 1/n
worst = 0
for n in list(range(1, 2000)) + [10**4, 10**6]:
    K = int(12 * sqrt(n)) + 10
    for p in (0, 1):
        s = sum(exp(-k * k / n) for k in range(-K - 1, K + 2) if k % 2 == p)
        worst = max(worst, s / (1 + 0.5 * sqrt(pi * n)))
print("largest inner sum / (1+sqrt(pi n)/2):", round(worst, 6))

for n in (100, 1000, 10**6):
    lo, hi = 1, n
    while lo < hi:
        m = (lo + hi) // 2
        if lgamma(m + 1) > lnU(n):
            hi = m
        else:
            lo = m + 1
    print(f"C: n={n} smallest k with k! > U(n): {lo}  share {lo/n:.4f}  margin ln {lgamma(lo+1)-lnU(n):.3f} / {lgamma(lo)-lnU(n):.3f}")
for e in (9, 20, 100, 1000):
    # share a with ln((a n)!) = ln U(n), n = 10^e, by the leading terms of Stirling
    L = e * log(10); c = 0.5 + log(0.5 * sqrt(pi))
    a = 0.5
    for _ in range(100):
        a = (0.5 * L + c) / (L + log(a) - 1)
    print(f"C: n=10^{e} share about {a:.4f}")
first = next(n for n in range(3, 10**4) if lnU(n) < log(2) + lgamma(n))
print("U(n) is below 2(n-1)! first at n =", first)
print("U(73) = %.3g ; (1.46 sqrt 73)^73 = %.3g" % (exp(lnU(73)), (1.46 * sqrt(73)) ** 73))

def lnPi2(n):  # ln of 2*prod_{j<n-1} (1+floor(sqrt j))
    return log(2) + sum(log(1 + math.isqrt(j)) for j in range(n - 1))

if len(sys.argv) > 1:
    G = {}
    for line in open(sys.argv[1]):
        t = line.split()
        if len(t) == 2 and t[0].isdigit():
            G[int(t[0])] = int(t[1])
    print("own counts equal the b-file, n=2..15:", all(own[n] == G[n] for n in own))
    top = max(G)
    print(f"b-file to n={top}: G(73)={G.get(73):.3g}")
    print("G(n) <= U(n) for all listed n>=1:", all(log(G[n]) <= lnU(n) for n in G if n >= 1))
    print("G(n) <= 2 prod(1+floor sqrt j) for all listed n>=2:", all(log(G[n]) <= lnPi2(n) + 1e-12 for n in G if n >= 2))
    print("2 prod at n=73: %.3g" % exp(lnPi2(73)))
    print("(G(73)/G(69))^(1/4)/sqrt(73) = %.4f, /sqrt(71) = %.4f" % (
        (G[73] / G[69]) ** .25 / sqrt(73), (G[73] / G[69]) ** .25 / sqrt(71)))
