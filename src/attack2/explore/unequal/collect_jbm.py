import sys, json
from tsat import solve, sym, show_sym
from bsym_seam import make_extra
from check import check_banana_BM
secs = float(sys.argv[1]); out = open(sys.argv[2], "a")
for spec in sys.argv[3:]:
    J, B = map(int, spec.split(','))
    for M in range(1, 6):
        r = solve(sym(J, B, M), secs, extra=make_extra(J * B))
        print((J, B, M), "none" if r is None else ("unknown" if r == "UNKNOWN" else "found"), flush=True)
        if r and r != "UNKNOWN":
            st = show_sym(J, B, M, *r); assert check_banana_BM(J, B, M, st) is None
            out.write(json.dumps([J, B, M, st]) + "\n"); out.flush(); break
