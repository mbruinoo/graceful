# q1A3.py -- A = 3 core data with q = 1 (tau = 3, beta = 1): gives S(J,3,M) for every M >= 1.
# Necessary (REPORT.md, Prop. 3): J = 0, 1 (mod 8).   python3 q1A3.py J1 J2 [secs]
import sys, json
from coresat import solve, realise
from verify_core import verify
from check3 import check
J1, J2 = int(sys.argv[1]), int(sys.argv[2]); secs = float(sys.argv[3]) if len(sys.argv) > 3 else 120
for J in range(J1, J2 + 1):
    C = solve(J, 3, 1, 3, secs)
    if not isinstance(C, dict): print(J, C, flush=True); continue
    ok = verify(C), {check(J, 3, M, realise(C, M)) for M in range(1, 31)}
    print(J, ok, flush=True)
    if ok[0] == "ok":
        open("certs_A3q1.jsonl", "a").write(json.dumps({k: C[k] for k in ("J", "A", "q", "tau", "beta", "core")}) + "\n")
