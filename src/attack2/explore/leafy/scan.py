# Coarse scan: which structural families of trees are 100% buildable (have a placement with trivial core), n=9..14.
# Data: ../unitstep/u<n>_shapes.txt (canon, placements, with_removable, buildable, edges of one placement).
import sys, networkx as nx
from collections import defaultdict
def load(n):
    out = []
    for line in open(f'../unitstep/u{n}_shapes.txt'):
        t = line.split(); edges = [tuple(map(int, e.split('-'))) for e in t[4:]]
        G = nx.Graph(edges); out.append((G, int(t[1]), int(t[3]), t[0]))
    return out
def feats(G):
    n = G.number_of_nodes(); L = [v for v in G if G.degree(v) == 1]; I = [v for v in G if G.degree(v) > 1]
    core = G.subgraph(I)
    lf = {v: sum(1 for w in G[v] if G.degree(w) == 1) for v in I}
    def is_cat(H):
        if H.number_of_nodes() <= 2: return True
        I2 = [v for v in H if H.degree(v) > 1]; S = H.subgraph(I2)
        return all(d <= 2 for _, d in S.degree())
    f = {}
    f['leaves>=internal'] = len(L) >= len(I)
    f['leaves>=internal-1'] = len(L) >= len(I) - 1
    f['2leaves>=internal'] = 2*len(L) >= len(I)
    f['every internal has leaf nbr'] = all(lf[v] >= 1 for v in I)
    f['every internal has >=2 leaf nbrs'] = all(lf[v] >= 2 for v in I)
    f['internal<=5'] = len(I) <= 5
    f['internal<=6'] = len(I) <= 6
    f['internal<=7'] = len(I) <= 7
    f['caterpillar'] = is_cat(G)
    f['lobster'] = is_cat(core) if len(I) > 0 else True
    f['diam<=5'] = nx.diameter(G) <= 5
    f['diam<=6'] = nx.diameter(G) <= 6
    f['leaves<=4'] = len(L) <= 4
    f['core-leaves have >=1 leaf (lobster-ish)'] = all(lf[v] >= 1 for v in I if core.degree(v) <= 1)
    f['every core leaf has >=2 leaves'] = all(lf[v] >= 2 for v in I if core.degree(v) <= 1)
    f['max deg>=n/3'] = max(d for _, d in G.degree()) * 3 >= n
    f['branch vertices<=1 (spider)'] = sum(1 for _, d in G.degree() if d >= 3) <= 1
    f['every internal deg>=3'] = all(G.degree(v) >= 3 for v in I)
    return f
for n in range(9, 15):
    tot = defaultdict(int); bad = defaultdict(int); ex = {}
    for G, pl, bu, c in load(n):
        for k, v in feats(G).items():
            if v:
                tot[k] += 1
                if bu == 0: bad[k] += 1; ex.setdefault(k, sorted(G.edges()))
    print(f'n={n}')
    for k in tot: print(f'   {k:45s} trees {tot[k]:5d}  unbuildable {bad[k]:3d}' + (f'  e.g. {ex[k]}' if bad[k] else ''))
