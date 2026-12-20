import sys
from freesearch import *
from fam4explore import tree
a, b, L = map(int, sys.argv[1:4]); useD = len(sys.argv) > 4
adj = adj_of(tree(a, b, L))
r = chain(adj, useD=useD, limit=300000)
if r:
    for l in r: print(' '.join(l))
else: print('none')
