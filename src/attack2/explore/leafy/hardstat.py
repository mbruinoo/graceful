# hardstat.py : profile of the trees with no buildable placement (missing<n>.txt) against all trees:
# longest bare pendant path (leaf, then degree-2 vertices), and number of pendant paths of length >= 2.
import networkx as nx, collections
def legs(G):
    out = []
    for v in G:
        if G.degree(v) != 1: continue
        L, p, u = 1, v, next(iter(G[v]))
        while G.degree(u) == 2: p, u = u, [x for x in G[u] if x != p][0]; L += 1
        out.append(L)
    return out
def prof(G): l = legs(G); return (max(l), sum(1 for x in l if x >= 2))
for n in range(12, 16):
    allc = collections.Counter(prof(T) for T in nx.nonisomorphic_trees(n))
    hard = collections.Counter()
    for l in open(f'missing{n}.txt'):
        t = [int(x) for x in l.replace('-', ' ').split()]; G = nx.Graph(list(zip(t[::2], t[1::2]))); hard[prof(G)] += 1
    tot = sum(hard.values())
    print(f'n={n}: hard {tot}')
    bymax = collections.Counter(); amax = collections.Counter()
    for (a, b), c in hard.items(): bymax[a] += c
    for (a, b), c in allc.items(): amax[a] += c
    print('  longest leg: hard/all', ' '.join(f'{k}:{bymax[k]}/{amax[k]}' for k in sorted(amax)))
    b2 = collections.Counter(); a2 = collections.Counter()
    for (a, b), c in hard.items(): b2[b] += c
    for (a, b), c in allc.items(): a2[b] += c
    print('  legs of length>=2: hard/all', ' '.join(f'{k}:{b2[k]}/{a2[k]}' for k in sorted(a2)))
