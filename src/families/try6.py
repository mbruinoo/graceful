import sys
from search import search
L, a = int(sys.argv[1]), int(sys.argv[2])
Q = ['A', 'w'] + ['p%d' % i for i in range(1, L + 1)]
M = len(Q); line = [None] * M
for i, q in enumerate(Q): line[i // 2 if i % 2 == 0 else M - 1 - i // 2] = q
par = {'w': 'A'}
for i in range(1, L + 1): par['p%d' % i] = Q[i]
for j in range(1, a + 1): par['x%d' % j] = 'A'; par['y%d' % j] = 'B'
par['B'] = 'w'
for first in (['B'],[]):
    l0 = (['B'] + line) if first else line
    steps = [[('x%d' % j, 'A'), ('y%d' % j, 'B')] for j in range(1, a + 1)]
    if not first: steps.append([('B', 'w')])
    sols = search(l0, steps, par)
    print('B first' if first else 'B last', len(sols))
    for s in sols[:6]: print('   ', ' '.join(s[-1]))
