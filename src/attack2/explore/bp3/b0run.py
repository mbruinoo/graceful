# b0run.py: BP_J with the bottom minima pinned to B0 (odds with 5 -> 6); (II) by the zigzag formula
# (bq.w0); (I) by CP-SAT (m1.solve with Bpin).  Verified solutions are written as cores.
import sys, json
from m1 import solve
from bq import B0, w0
from bp import check_bp, to_core
from certs import verify_core
secs = float(sys.argv[2]); out = sys.argv[3]
for J in [int(a) for a in sys.argv[1].split(",")]:
    r, dt = solve(J, secs, Bpin=B0(J))
    if isinstance(r, str): print(J, r, round(dt, 1), flush=True); continue
    part = r[0]; w = {t: w0(J, p[0]) for t, p in part.items()}
    assert check_bp(J, part, w) is True
    C = to_core(J, part, w); v = verify_core(C)
    print(J, "SAT", round(dt, 1), "verified", v, flush=True)
    if v: open(out, "a").write(json.dumps(C) + "\n")
