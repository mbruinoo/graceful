# qsum.py: chain-quarter pins, (I) plus only the sum condition sum(B) = J^2 + 1 (no matching).
import sys
from quart import pins
from win import solve_win
J = int(sys.argv[1]); ds = tuple(int(a) for a in sys.argv[2].split(",")); rad = int(sys.argv[3]); secs = float(sys.argv[4])
P = pins(J, ds, rad, 3)
Ts = sorted(set(P.values()))
Bp = sum(min(x for x in P if P[x] == t) for t in Ts)
def ex(md, z, mn, y):
    md.Add(sum(x * v for (x, t), v in mn.items()) == J * J + 1 - Bp)
r, dt = solve_win(J, P, secs, noII=True, extra=ex)
print(J, ds, r if isinstance(r, str) else "SAT", round(dt, 1))
if not isinstance(r, str):
    sh = r[0]; part = {}
    for x in range(1, 2 * J + 1): part.setdefault(sh[x], []).append(x)
    B = sorted(p[0] for p in part.values())
    from bp import match_B
    print("B deviations:", [b for b in B if b % 2 == 0], [x for x in range(1, 2 * J, 2) if x not in B], "match:", match_B(J, B) is not None)
