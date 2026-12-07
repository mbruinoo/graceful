# Doubling D(q): original label x -> 2x, corona leaf of x at 2(m0-x)+1. Is D(q) buildable when q is?
import sys
from corona import placements
from corona2 import buildable, removable_leaves
def D(a):
    m0 = len(a); m = 2*m0 + 1; b = [None]*m
    for d in range(1, m0+1): b[2*d-1] = 2*a[d-1]
    for x in range(m0+1):
        y = 2*(m0-x)+1; lo, hi = min(2*x, y), max(2*x, y); b[hi-lo-1] = lo
    assert None not in b
    return tuple(b)
for n0 in range(2, int(sys.argv[1])+1):
    cnt = {}
    for a in placements(n0):
        k = (buildable(a), buildable(D(a)))
        cnt[k] = cnt.get(k, 0) + 1
    print(n0, cnt); sys.stdout.flush()
