# seedfeat.py FILE... : smallest-core size of each hard tree (treecore output) against visible features.
import sys, networkx as nx, collections
def feats(G):
    deg = dict(G.degree()); leaves = sum(1 for v in G if deg[v] == 1)
    bare = sum(1 for v in G if deg[v] > 1 and all(deg[u] > 1 for u in G[v]))
    tails = []
    for v in G:
        if deg[v] != 1: continue
        L, p, u = 1, v, next(iter(G[v]))
        while deg[u] == 2: p, u = u, [x for x in G[u] if x != p][0]; L += 1
        tails.append(L)
    return dict(diam=nx.diameter(G), leaves=leaves, bare=bare, tail=max(tails), branch=sum(1 for v in G if deg[v] >= 3))
for f in sys.argv[1:]:
    rows = collections.defaultdict(list)
    for l in open(f):
        a, core, orig = l.split('|'); k = int(a.split()[1]); t = list(map(int, orig.split())); G = nx.Graph(list(zip(t[::2], t[1::2])))
        ct = [tuple(map(int, e.split('-'))) for e in core.split()]; C = nx.Graph(ct)
        rows[k].append((feats(G), nx.weisfeiler_lehman_graph_hash(C), core.strip()))
    print(f)
    for k in sorted(rows):
        R = rows[k]; print(f"  seed {k}: {len(R)} trees; " + '; '.join(f"{key} " + ' '.join(f"{v}:{c}" for v, c in sorted(collections.Counter(r[0][key] for r in R).items())) for key in ['diam', 'leaves', 'bare', 'tail', 'branch']))
        shapes = collections.Counter(r[1] for r in R); print(f"     seed shapes (by tree): {len(shapes)} distinct; examples: " + ' | '.join(sorted({r[2] for r in R})[:3]))
