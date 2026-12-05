import sys
from tsat import solve, sym, show_sym
from check import check_banana_BM
secs = float(sys.argv[1])
for spec in sys.argv[2:]:
    J, B, M = map(int, spec.split(','))
    r = solve(sym(J, B, M), secs)
    if r is None or r == "UNKNOWN": print((J, B, M), r, flush=True); continue
    st = show_sym(J, B, M, *r)
    assert check_banana_BM(J, B, M, st) is None
    print((J, B, M), st, flush=True)
