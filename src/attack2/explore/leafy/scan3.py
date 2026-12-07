import sys, networkx as nx
from collections import defaultdict
from scan2 import canon, feats
n = int(sys.argv[1]); pre = sys.argv[2]; K = int(sys.argv[3]) if len(sys.argv) > 3 else 0
cost = {l.split()[0]: int(l.split()[1]) for l in open(f'{pre}{n}_cost.txt')}
tot = defaultdict(int); bad = defaultdict(int)
for G in nx.nonisomorphic_trees(n):
    c = cost.get(canon(G), 99)
    for k, v in feats(G).items():
        if v: tot[k] += 1; bad[k] += c > K
print(f'n={n}: trees with least cost > {K}: {sum(1 for _ in [0]) and None}')
for k in tot: print(f'   {k:38s} trees {tot[k]:6d}  cost>{K} {bad[k]:5d}')
