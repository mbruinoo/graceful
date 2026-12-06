"""Existence check by CP-SAT, every solution re-checked from the definition
(check.py).  Usage: observe.py M  -> all m<=M, all k in [2m+1, 6m+4]."""
import sys, time
from solve import solve
from check import check
from deal_check import replay
M = int(sys.argv[1]); m0 = int(sys.argv[2]) if len(sys.argv) > 2 else 1
for m in range(m0, M+1):
    bad = []
    t0 = time.time()
    for k in range(2*m+1, 6*m+5):
        r = solve(m, k, time=300)
        if not (isinstance(r, list) and check(m, k, r) is True and replay(m, r) is True): bad.append((k, r if not isinstance(r, list) else "check failed"))
    print(m, "window [%d,%d]" % (2*m+1, 6*m+4), "all found" if not bad else bad, "%.0fs" % (time.time()-t0)); sys.stdout.flush()
