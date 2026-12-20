import sys
from freesearch import *
from fam4explore import tree
for L in range(2, 8):
    row = []
    for a in range(1, 7):
        par = tree(a, 0, L); del par['B']; adj = adj_of(par)
        r = chain(adj, goal=lambda l: l[0] == 'w' or l[-1] == 'w', limit=100000)
        row.append('Y' if r else '.')
    print(L, ' '.join(row))
