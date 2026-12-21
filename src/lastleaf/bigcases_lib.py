# bigcases_lib.py: tree makers shared by bigcases.py and chainbig.py; make(fam,N,SEED,i) returns edges with the
# prescribed leaf x relabelled to N-1.
import random
def prufer(n, rng):
    s = [rng.randrange(n) for _ in range(n - 2)]; deg = [1] * n
    for x in s: deg[x] += 1
    E = []
    for x in s:
        l = min(i for i in range(n) if deg[i] == 1); E.append((l, x)); deg[l] -= 1; deg[x] -= 1
    u, v = [i for i in range(n) if deg[i] == 1]; E.append((u, v)); return E
def bfs(A, s):
    d = {s: 0}; q = [s]
    for v in q:
        for y in A[v]:
            if y not in d: d[y] = d[v] + 1; q.append(y)
    return d
def make(fam, N, SEED, i):
    rng = random.Random(SEED * 1000 + i); n = N
    if fam == "random":
        E = prufer(n, rng); A = {v: [] for v in range(n)}
        for a, b in E: A[a].append(b); A[b].append(a)
        ecc = {v: max(bfs(A, v).values()) for v in range(n)}; c = min(ecc, key=lambda v: ecc[v]); dc = bfs(A, c)
        x = max((v for v in range(n) if len(A[v]) == 1), key=lambda v: dc[v])
    elif fam == "spider":
        k = rng.randint(3, 6); cuts = sorted(rng.sample(range(1, n - 1), k - 1)); L = [b - a for a, b in zip([0] + cuts, cuts + [n - 1])]
        E = []; v = 1; tips = []
        for l in L:
            prev = 0
            for j in range(l): E.append((prev, v)); prev = v; v += 1
            tips.append((l, prev))
        x = max(tips)[1]
    else:
        p = rng.randint(1, n - 7); q = n - 6 - p
        E = [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5)]; v = 6
        for j in range(p): E.append((4, v)); v += 1
        for j in range(q): E.append((5, v)); v += 1
        x = 3
    # relabel so that x is the last vertex
    perm = list(range(n)); perm[x], perm[n - 1] = perm[n - 1], perm[x]
    E = [(perm[a], perm[b]) for a, b in E]
    return E
