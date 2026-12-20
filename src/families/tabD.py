import sys
from freesearch import *
from fam4explore import tree
for L in [2,4,5,7,8]:
    row = []
    for a in range(1, 6):
        par = tree(a, 0, L); del par['B']; adj = adj_of(par)
        r = chain(adj, goal=lambda l: l[0] == 'w' or l[-1] == 'w', useD=True, limit=30000)
        row.append('Y' if r else '.')
        if r and a<=3: print(L,a,' | '.join(' '.join(x) for x in r[-4:]))
    print(L, ' '.join(row), flush=True)
