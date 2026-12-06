# dccrun.py: BP_J with the bottom pairing fixed to the DCC pattern (chain2.mkpairs("DCC", 2)) and
# B = B0; only the shifts are searched.  Verified solutions are written as cores.
import sys, json
from chain import solve
from chain2 import mkpairs
from bq import w0
from bp import check_bp, to_core
from certs import verify_core
pairs = mkpairs("DCC", 2)
secs = float(sys.argv[2]); out = sys.argv[3]
for J in [int(a) for a in sys.argv[1].split(",")]:
    r, dt = solve(J, secs, pairs_fn=pairs)
    if isinstance(r, str): print(J, r, round(dt, 1), flush=True); continue
    w = {t: w0(J, p[0]) for t, p in r.items()}
    assert check_bp(J, r, w) is True
    C = to_core(J, r, w); v = verify_core(C)
    print(J, "SAT", round(dt, 1), "verified", v, flush=True)
    if v: open(out, "a").write(json.dumps(C) + "\n")
