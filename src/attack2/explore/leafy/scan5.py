# Sharpen the leafy observations: k = number of internal vertices with no leaf neighbour; d2 = vertices of degree 2.
import sys, networkx as nx
from collections import defaultdict
from scan2 import canon
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    good = set(l.split()[0] for l in open(f'g{n}_shapes.txt'))
    A = defaultdict(lambda: [0, 0, None]); B = defaultdict(lambda: [0, 0, None])
    for G in nx.nonisomorphic_trees(n):
        ok = canon(G) in good
        L = {v for v in G if G.degree(v) == 1}
        k = sum(1 for v in G if v not in L and not any(w in L for w in G[v]))
        d2 = sum(1 for v in G if G.degree(v) == 2)
        for D, key in ((A, k), (B, d2)):
            D[key][0] += 1
            if not ok:
                D[key][1] += 1
                if D[key][2] is None: D[key][2] = sorted(G.edges())
    print(f'n={n}  internal vertices without a leaf neighbour = k: trees / unbuildable')
    for k in sorted(A): print(f'    k={k}: {A[k][0]} / {A[k][1]}' + (f'   e.g. {A[k][2]}' if A[k][1] and A[k][1] == A[k][1] and all(A[j][1] == 0 for j in A if j < k) else ''))
    print(f'n={n}  vertices of degree 2 = d: trees / unbuildable')
    for k in sorted(B): print(f'    d={k}: {B[k][0]} / {B[k][1]}' + (f'   e.g. {B[k][2]}' if B[k][1] and all(B[j][1] == 0 for j in B if j < k) else ''))
    sys.stdout.flush()
