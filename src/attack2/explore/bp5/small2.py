# small2.py: solve the index problem of a kind at single K and verify the cell solution with bp3's
# check_bp + treechk (via family.full / mkcore.verify).  usage: BP5KIND=J2 python3 small2.py 5,6,7 60
import sys, os, json
from idx import solve
from family import full
from mkcore import verify
kind = os.environ.get("BP5KIND", "J3")
for K in [int(a) for a in sys.argv[1].split(",")]:
    st, sol = solve(K, secs=float(sys.argv[2]))
    if not sol: print(K, st); continue
    J, prs, Q = full(K, sol, kind)
    ok, C = verify(J, prs, Q, range(2, 7))
    print(K, "J", J, st, "verified" if ok is True else C, flush=True)
    json.dump(dict(kind=kind, K0=K, D=2, blocks=[(p, u, v, 1, 0, 0, 0) for u, p, v in sol]), open(f"single_{kind}_K{K}.json", "w"))
