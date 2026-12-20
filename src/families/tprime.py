import sys
from freesearch import *
from fam4explore import tree
a, L = map(int, sys.argv[1:3])
par = tree(a, 0, L); del par['B']
adj = adj_of(par)
r = chain(adj, goal=lambda l: l[0] == 'w' or l[-1] == 'w')
if r:
    for l in r: print(' '.join(l))
else: print('none')
