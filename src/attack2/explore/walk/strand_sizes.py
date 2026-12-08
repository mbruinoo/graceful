# Strand rule at n ~ 50, 100, 200: (i) random spiders (gen.py), (ii) spiders drawn near the condition.
import random, collections
from gen import leafy
from strand import r_interval, strand_build
def legs_of(adj):
    out = []
    for f in adj[0]:
        if len(adj[f]) == 1: continue
        leg = []; prev, v = 0, f
        while True:
            inner = [w for w in adj[v] if w != prev and len(adj[w]) > 1]
            leg.append(sum(1 for w in adj[v] if w != prev and len(adj[w]) == 1))
            if not inner: break
            prev, v = v, inner[0]
        out.append(leg)
    return out, sum(1 for w in adj[0] if len(adj[w]) == 1)
R = random.Random(11)
for N in (50, 100, 200):
    ok = 0; T = 40
    for _ in range(T):
        adj, tag, w = leafy('spider', N, R)
        legs, beta = legs_of(adj)
        if r_interval(beta, legs): ok += 1
    print(f'(i) n={N}: random spiders (gen.py) satisfying W(r): {ok}/{T}')
for N in (50, 100, 200):
    tab = collections.Counter(); sizes = []
    for _ in range(40):
        while True:
            d = R.randint(2, 4); k = 2 * d - 1; s = R.randint(d - 1, d + 3); sp = R.randint(0, max(0, s // (d - 1) - 1))
            h = R.randint(1, 8)
            legs = [[R.randint(s, s + sp) for _ in range(h + (j < R.randint(0, k)))] for j in range(k)]
            beta = 2 * (d - 1) * (s + sp) + R.randint(0, 3)
            n = 1 + beta + sum(len(l) + sum(l) for l in legs)
            if abs(n - N) <= N // 10: break
        iv = r_interval(beta, legs)
        if iv:
            res, adj = strand_build(beta, legs, iv[0] + 1); tab[('W', res)] += 1; sizes.append(len(adj))
        else: tab['no W'] += 1
    print(f'(ii) n~{N}: {dict(tab)}  sizes {min(sizes) if sizes else "-"}..{max(sizes) if sizes else "-"}')
