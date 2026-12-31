"""Reader B's check of notes/proofs/fronts_B_31dec.md.  Run from the repository root.  Needs only the standard library."""
import re, math, random, itertools

# ---- Theorem 2: read the numbers, rebuild the pieces from their descriptions ----
# code: (name, leaves per path node, block path nodes, start path nodes); a fork unit is path node - hanging node - two leaves
SHAPES = {('fork',8): ('fork',8,8), ('two',12): (2,12,6), ('d3',6): (3,6,3), ('d3',8): (3,8,4), ('d4',4): (4,4,2), ('d5',4): (5,4,2)}
def piece(kind, units, start=False):
    E, n, prev = [], 0, None
    for _ in range(units):
        u = n; n += 1
        if prev is not None: E.append((prev, u))
        prev = u
        if kind == 'fork' and not start:
            h = n; E += [(u,h), (h,h+1), (h,h+2)]; n += 3
        else:
            for _ in range(1 if kind == 'fork' else kind): E.append((u, n)); n += 1
    return n, E
def parse(s): return [(c, int(v)) for c, v in re.findall(r'([LH])(\d+)', s)]
seen = []
for line in open('src/blurred/fronts_blocks.txt'):
    g = re.match(r'FOUND (\S+) k=(\d+) m=(\d+) block (.*) start (.*)', line)
    name, k, m = g[1], int(g[2]), int(g[3]); B, S = parse(g[4]), parse(g[5])
    kind, bu, su = SHAPES[name, k]
    (nb, EB), (ns, ES) = piece(kind, bu), piece(kind, su, True)
    assert (len(B), len(S), len(EB), len(ES)) == (nb, ns, 2*m+1, m)
    def places(T, E):
        assert all(T[a][0] != T[b][0] for a, b in E)          # every edge joins low and high
        return sorted(T[a][1] + T[b][1] for a, b in E)
    assert places(S, ES) == list(range(m))                    # (a)
    assert places(B, EB) == list(range(m, 3*m)) + [3*m+1]
    for side in 'LH':
        t = [v for c, v in B if c == side]; x = [v for c, v in S if c == side]
        assert len(set(t)) == len(t) and len(set(x)) == len(x)  # (b)
        top = max(t + x); j = 0
        while j == 0 or 3**(j-1) <= top:                      # (c), past the point where all quotients are 0
            if j: assert not {v // 3**j for v in t} & set(t)
            assert not {v // 3**j for v in x} & set(t)
            j += 1
    for K in range(7):                                        # build the front itself
        nodes, edges = list(S), list(ES)
        for lv in range(K):
            for r in range(3**lv):
                o = len(nodes); nodes += [(c, 3**lv*v + r) for c, v in B]; edges += [(a+o, b+o) for a, b in EB]
        low = [v for c, v in nodes if c == 'L']; high = [v for c, v in nodes if c == 'H']
        assert len(set(low)) == len(low) and len(set(high)) == len(high)
        N = max(low) + max(high) + 1
        f = [v if c == 'L' else N - v for c, v in nodes]
        assert len(set(f)) == len(f) and min(f) >= 0
        lengths = sorted(abs(f[a] - f[b]) for a, b in edges)
        M = m * 3**K
        want = sorted([N - p for p in range(M)] + [N - M - j for j in range(1, 3**K, 2)])
        assert lengths == want
    seen.append((name, k)); print('Theorem 2', name, 'path', bu, 'm', m, ': (a)-(c) hold; fronts K=0..6 right')
assert sorted(seen) == sorted(SHAPES)

# ---- Theorem 1 and its W form: every graceful labelling of a tree with N <= 9 edges ----
kap = 3 - 2*math.sqrt(2)
def labellings(N):
    par = list(range(N+1)); E = []
    def find(x):
        while par[x] != x: x = par[x]
        return x
    def go(l):
        if l == 0: yield E; return
        for a in range(N+1-l):
            x, y = find(a), find(a+l)
            if x != y:
                par[x] = y; E.append((a, a+l)); yield from go(l-1); E.pop(); par[x] = x
    yield from go(N)
count = 0
for N in range(2, 10):
    for E in labellings(N):
        count += 1
        nb = [[] for _ in range(N+1)]
        for a, b in E: nb[a].append(b); nb[b].append(a)
        t = [min(v, N-v) for v in range(N+1)]
        coef = []
        for v in range(N+1):
            l = sum(len(nb[u]) == 1 for u in nb[v]); coef.append(1 - (len(nb[v])-l)/2 - kap*l)
        for Z in range(1, N//2+1):
            inner = [v for v in range(N+1) if len(nb[v]) > 1 and t[v] < Z]
            W = {v for a, b in E if N-(b-a) < Z for v in (a, b)}
            assert all(t[v] < Z for v in W)
            bound = 2 - 2/(Z+1) + 1e-12
            assert sum(coef[v]/(t[v]+1) for v in inner) <= bound
            assert sum((coef[v] if v in W else 1)/(t[v]+1) for v in inner) <= bound
print('Theorem 1 and the W form: all', count, 'graceful labellings with 2..9 edges')
print('fork coefficient', 1-.5-2*kap, ' 2/coefficient', 2/(1-.5-2*kap))

# ---- Proposition 3 and Lemma 4 on random trees ----
def rtree(n, D):
    deg = [0]*n; A = [[] for _ in range(n)]
    for v in range(1, n):
        u = random.choice([u for u in range(v) if deg[u] < D]); A[u].append(v); A[v].append(u); deg[u] += 1; deg[v] += 1
    return A
random.seed(1); tested = 0
for _ in range(3000):
    n = random.randint(7, 300); D = random.randint(3, 8); A = rtree(n, D)
    leaf = [len(a) == 1 for a in A]; L = sum(leaf)
    if L >= 6:
        pos = [1+math.sqrt(2) if leaf[v] else 1 for v in range(n)]
        assert sum(1/p for p in pos) < 2*sum(1/(pos[u]+pos[v]) for u in range(n) for v in A[u] if u < v)
    root = leaf.index(False); order = [root]; par = {root: None}
    for u in order:
        for v in A[u]:
            if v != par[u]: par[v] = u; order.append(v)
    left = [int(x) for x in leaf]; pieces = 0
    for u in reversed(order):                  # children come before parents
        left[u] += sum(left[v] for v in A[u] if v != par[u])
        if left[u] >= 6:
            assert left[u] <= 5*max(map(len, A)); left[u] = 0; pieces += 1
    assert pieces >= L/(6*max(map(len, A))) - 1; tested += 1
print('Proposition 3 and Lemma 4:', tested, 'random trees')
