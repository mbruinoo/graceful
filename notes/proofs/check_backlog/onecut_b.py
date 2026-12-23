"""Item 3. List D, from the definition: every gracefully labelled tree on slots, kept if some staircase shares all its edges but exactly one or none (the staircase is found by a walk
over its low ends, no choice of removed edge is made). List C, from the criterion: nested pairs of staircases, and leaves moved to the far side. Compare as sets of trees that are not caterpillars.
usage: onecut_b.py full pruned   (full: every graceful labelling; pruned: branches of the search with two misses cut off)"""
import sys, itertools
from functools import lru_cache
def adj(n, E):
    A = [[] for _ in range(n)]
    for a, b in E: A[a].append(b); A[b].append(a)
    return A
def canon(n, E):
    A = adj(n, E); seen = [0]; par = {0: -1}
    for v in seen:
        for w in A[v]:
            if w != par[v]: par[w] = v; seen.append(w)
    if len(seen) != n: return None
    size = [1] * n; heavy = [0] * n
    for v in reversed(seen):
        if par[v] >= 0: size[par[v]] += size[v]; heavy[par[v]] = max(heavy[par[v]], size[v])
    def code(v, p): return "(" + "".join(sorted(code(w, v) for w in A[v] if w != p)) + ")"
    return min(code(v, -1) for v in range(n) if 2 * max(heavy[v], n - size[v]) <= n)      # centroid(s)
def cat(n, E):
    A = adj(n, E); return all(sum(len(A[w]) > 1 for w in A[v]) <= 2 for v in range(n))
def stairs(n):
    if n == 1: return [[]]
    out = []
    for bits in itertools.product((0, 1), repeat=n - 2):
        i = 0; E = [(0, n - 1)]
        for k, b in zip(range(n - 2, 0, -1), bits): i += b; E.append((i, i + k))
        out.append(E)
    return out
def definition(n, prune):
    D = set(); seenE = set()
    def go(k, E, st, p):                                         # st: low end of the staircase's last edge -> fewest misses so far
        if k == 0:
            if min(st.values()) <= 1 and not cat(n, E): D.add(canon(n, E))
            return
        for i in range(n - k):
            a, b = p[i], p[i + k]
            if a == b: continue
            s2 = {}
            for j, c in (st.items() if st else [(0, 0)]):
                for j2 in ((j, j + 1) if st else (0,)): c2 = c + (j2 != i); s2[j2] = min(s2.get(j2, 99), c2)
            if prune: s2 = {j: c for j, c in s2.items() if c <= 1}
            if s2: go(k - 1, E + [(i, i + k)], s2, [b if x == a else x for x in p])
    go(n - 1, [], {}, list(range(n))); return D
def criterion(n):
    nest, half = set(), set()
    for q in range(1, n):
        for P in S[n - q]:
            lo = max((a for a, b in P), default=-1) + 1          # low labels of P; one node counts as high (depth 0)
            for t in range(n - q - lo):
                u = lo + t + q; up = lambda v: v if v < lo else v + q
                if t < q:
                    for Q in S[q]:
                        E = [(up(a), up(b)) for a, b in P] + [(lo + a, lo + b) for a, b in Q] + [(lo + t, u)]
                        if not cat(n, E): nest.add(canon(n, E))
    for Z in S[n]:
        A = adj(n, Z)
        for w in range(n):
            if len(A[w]) == 1:
                z = A[w][0]; u = 2 * w - z
                if 0 <= u < n:
                    E = [e for e in Z if w not in e] + [(w, u)]
                    if not cat(n, E): half.add(canon(n, E))
    return nest, half
full, pr = int(sys.argv[1]), int(sys.argv[2]); S = {n: stairs(n) for n in range(1, pr + 1)}
for n in range(5, pr + 1):
    D = definition(n, n > full); nest, half = criterion(n)
    print(f"n={n} ({'every labelling' if n <= full else 'pruned'}): trees with a layout {len(D)}; criterion {len(nest | half)}: nested {len(nest)}, only halfway {len(half - nest)}; in one list only: {len(D ^ (nest | half))}", flush=True)
