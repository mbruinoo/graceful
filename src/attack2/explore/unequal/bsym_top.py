"""(J,B,M) with mids forced to the top J labels."""
import sys
from tsat import solve, sym, show_sym
secs = float(sys.argv[1])
def ex(md, lab, ln, par, verts):
    n = len(lab); m = n - 1; J = sum(1 for v in range(1, n) if par[v] == 0)
    for v in range(1, n):
        if par[v] == 0: md.Add(lab[v] > m - J)
for spec in sys.argv[2:]:
    J, B, M = map(int, spec.split(','))
    r = solve(sym(J, B, M), secs, extra=ex)
    if r is None or r == "UNKNOWN": print((J, B, M), r, flush=True); continue
    st = show_sym(J, B, M, *r)
    print((J, B, M), st, flush=True)
    for x, hubs in st:
        print("   mid", x, ["hub %d xh=%d leaflens %s" % (h, x - h, sorted(abs(l - h) for l in L)) for h, L in hubs])
