import sys, networkx as nx
from corona import placements
from alr import alr
from scan2 import canon, is_cat
n = int(sys.argv[1])
for a in placements(n):
    if alr(a):
        G = nx.Graph([(a[d-1], a[d-1]+d) for d in range(1, n)])
        if not is_cat(G): print(sorted(d for _, d in G.degree()), [(a[d-1], a[d-1]+d) for d in range(1, n)])
