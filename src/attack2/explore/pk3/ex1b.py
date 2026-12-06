import sys
from ex1 import *
for k in map(int, sys.argv[2:]):
    m = k//2; x = int(sys.argv[1])
    st, ob, P = solve(k, x, secs=60)
    if P is None: print(k, x, st); continue
    ex = [(i, j) for (i, j) in P if j-i != tmpl(k, x, i)]
    print(k, k%24, 'x=%d' % x, st, ob, [(i, j, j-i, i+j) for i, j in ex], flush=True)
