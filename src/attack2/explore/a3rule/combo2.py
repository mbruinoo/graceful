# combo2.py -- alpha + B1 fixed; remainder with the run objective, printed as runs.
import sys
from sk_struct import solve, blocks
from combo import fx
t = float(sys.argv[1])
for k in map(int, sys.argv[2:]):
    F = fx(k, 1); st, sol = solve(k, t, fix=F, obj=True)
    print("k", k, st, flush=True)
    if sol:
        free = {d: x for d, x in sol.items() if d not in F}
        for b in sorted(blocks(free), key=lambda b: -len(b)):
            print("   L %d..%d R %d..%d d %d..%d n %d" % (b[0][0], b[-1][0], b[0][0] + b[0][1], b[-1][0] + b[-1][1], b[0][1], b[-1][1], len(b)), flush=True)
