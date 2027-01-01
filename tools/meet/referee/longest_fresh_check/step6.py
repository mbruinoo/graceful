# Step 6: (i), (ii) with its intermediate bare-stretch bounds, (iii)'s inequality in Sigma d^k;
# all trees T on 2..11 nodes (T not a path for (ii)), every tree K with 1..5 edges, k = 2..6.
# Also the broom count and the three star / broom lower bounds of step 8.
import random
from common import *

def is_path(T):
    return max(len(a) for a in T) <= 2

def stretches(T):
    br = {v for v in range(len(T)) if len(T[v]) >= 3}
    seen, out = set(br), []
    for v in range(len(T)):
        if v not in seen:
            st, size = [v], 0
            seen.add(v)
            while st:
                x = st.pop(); size += 1
                for y in T[x]:
                    if y not in seen:
                        seen.add(y); st.append(y)
            out.append(size)
    return br, out

def diameter(T):
    def far(s):
        d = {s: 0}; st = [s]
        for x in st:
            for y in T[x]:
                if y not in d:
                    d[y] = d[x] + 1; st.append(y)
        return st[-1], d[st[-1]]
    return far(far(0)[0])[1]

def falling(d, k):
    r = 1
    for i in range(k):
        r *= d - i
    return r

def broom(k):
    e = [(0, 1), (0, 2), (0, 3)] + [(i, i + 1) for i in range(3, k)]
    return from_edges(k + 1, e)

def main():
    TS = trees(11)
    KS = [K for m in range(2, 7) for K in TS[m]]
    rng = random.Random(5)
    extra = []
    for _ in range(300):
        n = rng.randint(12, 24)
        a = [[]]
        bias = rng.choice([0, 1, 2])
        for v in range(1, n):
            p = rng.randrange(v) if bias == 0 else (v - 1 if rng.random() < .85 else rng.randrange(v)) if bias == 1 else min(rng.randrange(v), rng.randrange(v))
            a.append([p]); a[p].append(v)
        extra.append(a)
    stats = dict(ii=0, i=0, broom=0, star=0)
    worst = 0
    for label, group in (("all trees 2..11", [T for n in range(2, 12) for T in TS[n]]), ("300 random 12..24", extra)):
        for T in group:
            n = len(T); deg = [len(a) for a in T]
            br, st = stretches(T)
            b, M = len(br), max(deg)
            X = lambda q: sum(deg[v] ** q for v in br)
            P = path(n)
            for K in KS:
                q = len(K) - 1
                N = count(K, T)
                assert N <= (q + 1) * sum(d ** q for d in deg); stats["i"] += 1
                for k in range(2, 7):
                    assert (q + 1) * sum(d ** q for d in deg) <= (q + 1) * M ** max(q - k, 0) * sum(d ** k for d in deg)
                if not br:
                    continue
                NP = count(K, P)
                for k in range(2, 7):
                    x = max(q - k, 0)
                    bound = 4 * q * M ** x * X(k)
                    assert abs(N - NP) <= bound, (n, q, k, N, NP)
                    assert X(q) <= M ** x * X(k)
                    stats["ii"] += 1
                    worst = max(worst, abs(N - NP) / bound)
                assert abs(N - NP) <= 4 * q * X(q)
                if is_path(K):
                    bare = sum(2 * max(l - q, 0) for l in st)
                    assert len(st) <= X(1)
                    assert 2 * (n - b - q * X(1)) <= bare <= 2 * n
                    assert 0 <= N - bare <= (q + 1) * X(q)
                    assert b * 3 ** q <= X(q) and X(q) >= 3
                else:
                    assert NP == 0 and N <= (q + 1) * X(q)
            if not br:
                continue
            # step 8 lower bounds
            assert sum(d * (d - 1) for d in deg) - 2 * (n - 2) == sum((d - 1) * (d - 2) for d in deg)
            assert 9 * sum((d - 1) * (d - 2) for d in deg) >= 2 * X(2)
            assert 9 * sum(falling(d, 3) for d in deg) >= 2 * X(3)
            stats["star"] += 1
            for k in range(4, 8):
                if diameter(T) >= 2 * k:
                    br_n = count(broom(k), T)
                    assert br_n >= sum((deg[v] - 1) * (deg[v] - 2) for v in br)
                    S = sum(falling(d, k) for d in deg)
                    assert (S + br_n) * k ** k >= 2 * X(k)
                    stats["broom"] += 1
        print(label, "trees", len(group), "counts so far", stats, "largest |diff|/bound %.3f" % worst)

main()
