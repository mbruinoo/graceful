import sys
from ex1 import *
for k in map(int, sys.argv[1:]):
    m = k//2; best = None
    for x in range(max(0, k//12-3), k//12+3):
        st, ob, P = solve(k, x, secs=40)
        if P is None: continue
        ex = [(i, j, j-i, i+j) for (i, j) in P if j-i != tmpl(k, x, i)]
        print(k, k%24, 'x=%d' % x, st, ob, ex, flush=True)
