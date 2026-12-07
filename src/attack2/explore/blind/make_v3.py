# Blind 3: two unlabelled groups at 8 points. Group A = nothing can be removed (no removable leaf, no removable 2-leg); group B = something can.
import itertools, random
random.seed(11); n = 8; m = n - 1; A = []; B = []
for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
    E = [(pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1)]; par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    ok = True
    for a, b in E:
        ra, rb = f(a), f(b)
        if ra == rb: ok = False; break
        par[ra] = rb
    if not ok: continue
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    def good(dele):
        mp = {}; k = 0
        for x in range(n):
            if x not in dele: mp[x] = k; k += 1
        L = [abs(mp[a] - mp[b]) for a, b in E if a in mp and b in mp]; return len(set(L)) == len(L)
    can = False
    for v in range(n):
        if len(adj[v]) == 1:
            w = adj[v][0]; can |= good({v}) or (len(adj[w]) == 2 and good({v, w}))
    (B if can else A).append(E)
print(len(A), len(B))
out = []
for name, G in (("GROUP A", random.sample(A, 45)), ("GROUP B", random.sample(B, 45))):
    out.append(name)
    for E in G: random.shuffle(E); out.append(str(E))
open("v3.txt", "w").write("\n".join(out) + "\n")
