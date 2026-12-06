# Referee's implementation of Theorem A, written from REPORT.md section 3 alone.
# Input: positive part P (multiset containing 1..M), n1, n2 with n1 + 2 n2 = sum P.
# Every step's claim is asserted; random choices (pairing is forced, but Euler trail,
# o' distribution) are randomised to stress the argument.
import random, sys
from collections import Counter, defaultdict
from common import *

def construct(P, n1, n2, rng):
    M = max(P); sigma = sum(P); r = sigma % 2
    assert n1 + 2 * n2 == sigma and set(range(1, M + 1)) <= set(P)
    K = (M + 1) // 2
    # step 1: graph. edges: list of [u, v, label]
    edges = []
    for h in P:
        k = h // 2
        if h % 2: edges.append([k, k + 1, h])
        else: edges.append([k, k, h])
    for e in edges: assert 0 <= e[0] <= K and 0 <= e[1] <= K and e[0] + e[1] == e[2]
    def degs():
        d = [0] * (K + 1)
        for u, v, _ in edges: d[u] += 1; d[v] += 1
        return d
    # step 2: parity
    d = degs(); O = {v for v in range(K + 1) if d[v] % 2}
    T = set() if r == 0 else {0, 1}
    assert sum(1 for v in O if v % 2 == 0) % 2 == sigma % 2
    assert sum(1 for v in O if v % 2 == 1) % 2 == sigma % 2
    F = O ^ T
    assert sum(1 for v in F if v % 2 == 0) % 2 == 0 and sum(1 for v in F if v % 2 == 1) % 2 == 0
    # step 3: toggles
    usedk = set()
    for par in (0, 1):
        Fp = sorted(v for v in F if v % 2 == par)
        for j in range(0, len(Fp), 2):
            u, v = Fp[j], Fp[j + 1]
            for k in range(u + 1, v, 2):
                assert 1 <= k <= K - 1 and 2 * k <= M and k not in usedk
                usedk.add(k)
                idx = next(i for i, e in enumerate(edges) if e[0] == k and e[1] == k)
                edges[idx] = [k - 1, k + 1, 2 * k]
    d = degs(); assert {v for v in range(K + 1) if d[v] % 2} == T
    # step 4: Euler trail from 0 to r (Hierholzer with random order)
    adj = defaultdict(list)
    for i, (u, v, h) in enumerate(edges):
        adj[u].append(i)
        if u != v: adj[v].append(i)
    for v in adj: rng.shuffle(adj[v])
    used = [False] * len(edges)
    stack = [(0, None)]; trail = []
    while stack:
        v, ei = stack[-1]
        while adj[v] and used[adj[v][-1]]: adj[v].pop()
        if adj[v]:
            i = adj[v].pop(); used[i] = True
            u, w, _ = edges[i]
            stack.append((w if u == v else u, i))
        else:
            stack.pop(); trail.append((v, ei))
    trail.reverse()
    verts = [t[0] for t in trail]
    alpha = len(edges)
    assert len(verts) == alpha + 1 and all(used) and verts[0] == 0 and verts[-1] == r
    h = [verts[i - 1] + verts[i] for i in range(1, alpha + 1)]
    assert sorted(h) == sorted(P)
    o = [verts[i] for i in range(1, alpha)]          # o_1..o_{alpha-1}
    # step 5: overlaps
    assert n1 >= r and sum(o) == (sigma - r) // 2 and n2 <= sum(o)
    op = [0] * len(o); rem = n2
    idxs = list(range(len(o))); rng.shuffle(idxs)
    # random distribution with 0 <= o'_i <= o_i
    while rem:
        i = rng.choice([j for j in idxs if op[j] < o[j]])
        op[i] += 1; rem -= 1
    # step 6: shape
    b = [0]
    for i in range(alpha - 1): b.append(b[i] + h[i] - op[i])
    c = [b[i] + h[i] for i in range(alpha)]
    beta = c[-1]
    assert all(b[i] <= b[i + 1] for i in range(alpha - 1)) and all(c[i] <= c[i + 1] for i in range(alpha - 1))
    assert all(b[i] <= c[i] for i in range(alpha)) and b[0] >= 0
    rho = lemmaS(b, c, beta)
    X = sorted(list(P) + [-1] * n1 + [-2] * n2)
    assert is_perm(rho) and jumps(rho) == X, (P, n1, n2, b, c)
    assert beta == n1 + n2
    return rho

def partitions_containing(maxsize):
    """multisets P of positive ints containing 1..M, |P| <= maxsize"""
    def rec(M, extra_budget, start):
        # extra elements chosen from [1..M], nonincreasing from start
        yield []
        for v in range(start, 0, -1):
            if extra_budget == 0: break
            for rest in rec(M, extra_budget - 1, v):
                yield [v] + rest
    for M in range(1, maxsize + 1):
        for extra in rec(M, maxsize - M, M):
            yield list(range(1, M + 1)) + extra

def all_cases(N):
    for P in partitions_containing(N - 1):
        sigma = sum(P)
        for n2 in range(0, sigma // 2 + 1):
            n1 = sigma - 2 * n2
            if len(P) + n1 + n2 <= N:
                yield P, n1, n2

if __name__ == "__main__":
    N = int(sys.argv[1]); R = int(sys.argv[2]); seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(1)
    cnt = Counter(); nrun = 0; edge = Counter()
    for P, n1, n2 in all_cases(N):
        size = len(P) + n1 + n2
        cnt[size] += 1
        for s in range(seeds):
            rho = construct(P, n1, n2, rng); nrun += 1
            # mirror: inverse permutation realises -X
            inv = [0] * len(rho)
            for x, y in enumerate(rho): inv[y - 1] = x + 1
            assert jumps(inv) == sorted(-v for v in jumps(rho))
        M = max(P)
        if M == 1: edge["M=1"] += 1
        if M == 2: edge["M=2"] += 1
        if n2 == 0: edge["n2=0"] += 1
        if len(P) == 1: edge["alpha=1"] += 1
        if sum(P) % 2 == 1 and len(P) <= 3: edge["r=1,alpha<=3"] += 1
    print("exhaustive |X|<=%d: %d multisets (zero-free), %d constructions, all verified" % (N, sum(cnt.values()), nrun))
    print("by size:", [cnt[s] for s in range(2, N + 1)])
    print("edge cases covered:", dict(edge))
    # random large
    big = 0
    for t in range(R):
        M = rng.randint(1, 60)
        P = list(range(1, M + 1)) + [rng.randint(1, M) for _ in range(rng.randint(0, 80))]
        sigma = sum(P)
        n2 = rng.choice([0, sigma // 2, rng.randint(0, sigma // 2)])
        n1 = sigma - 2 * n2
        construct(P, n1, n2, rng); big += 1
    print("random large: %d verified" % big)
