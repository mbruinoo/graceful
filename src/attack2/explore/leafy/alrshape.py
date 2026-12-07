# Which trees have a placement in which every leaf is removable (ALR)?  All placements, n <= N.
import sys, networkx as nx
from corona import placements
from alr import alr
from scan2 import canon, is_cat
for n in range(3, int(sys.argv[1]) + 1):
    tot = nalr = 0; shapes = set(); noncat = 0; buildable_alr = 0
    for a in placements(n):
        tot += 1
        if alr(a):
            nalr += 1; G = nx.Graph([(a[d-1], a[d-1]+d) for d in range(1, n)])
            shapes.add(canon(G)); noncat += not is_cat(G)
    print(f'n={n}: placements {tot}, ALR {nalr}, ALR shapes {len(shapes)}, ALR placements of non-caterpillars {noncat}'); sys.stdout.flush()
