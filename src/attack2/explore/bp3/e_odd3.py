# e_odd3.py: (I) with B = odds with 5 -> 6 (a = 3), for a list of J.
import sys
from m1 import solve, show
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    B = [2 * i - 1 for i in range(1, J + 1) if i != 3] + [6]
    r, dt = solve(J, secs, Bpin=B)
    print(J, round(dt, 1), r if isinstance(r, str) else show(J, r[0]), flush=True)
