import sys
from fold import solve, show, blocks, unfold, check_F
for tok in sys.argv[2:]:
    p, q = map(int, tok.split(","))
    r = solve(p, q, float(sys.argv[1]))
    if r is None: print(p, q, "none"); continue
    tau, typ, opt = r
    print(p, q, len(blocks(tau, typ)), "opt" if opt else "", show(tau, typ), flush=True)
