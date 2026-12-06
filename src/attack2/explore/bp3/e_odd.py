# e_odd.py: (I) with B pinned to the odd numbers with 2a-1 replaced by 2a.  Which a are feasible?
import sys
from m1 import solve, show
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    res = []
    for a in range(1, J):
        B = [2 * i - 1 for i in range(1, J + 1) if i != a] + [2 * a]
        r, dt = solve(J, secs, Bpin=B, workers=2)
        res.append((a, r if isinstance(r, str) else "SAT"))
    print(J, " ".join(f"{a}:{r}" for a, r in res), flush=True)
