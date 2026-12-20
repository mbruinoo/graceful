import sys
from freesearch import *
from fam4explore import tree
a, b, L = map(int, sys.argv[1:4])
adj = adj_of(tree(a, b, L))
for Q in (['x1', 'A', 'w'] + ['p%d' % i for i in range(1, L + 1)], ['y1', 'B', 'w'] + ['p%d' % i for i in range(1, L + 1)],
          ['x1','A','w','B','y1'], ['p%d' % i for i in range(L, 0, -1)] + ['w', 'A', 'x1']):
    M = len(Q); line = [None] * M
    for i, q in enumerate(Q): line[i // 2 if i % 2 == 0 else M - 1 - i // 2] = q
    r = chain(adj, useD=True, start=[line], limit=100000)
    print(Q[:3], 'none' if not r else ' / '.join(' '.join(l) for l in r[1:]))
