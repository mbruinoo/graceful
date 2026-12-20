import sys
from freesearch import *
from fam4explore import tree
from tail import zigzag
from check import check_chain
a, b, L = map(int, sys.argv[1:4])
adj = adj_of(tree(a, b, L))
Q = ['A', 'w'] + ['p%d' % i for i in range(1, L + 1)]
# zigzag line q0 at slot 0, q1 at top
M = len(Q); line = [None] * M
for i, q in enumerate(Q): line[i // 2 if i % 2 == 0 else M - 1 - i // 2] = q
assert ok(line, adj)
r = chain(adj, useD=True, start=[line], limit=200000)
if r:
    for l in r: print(' '.join(l))
else: print('none')
