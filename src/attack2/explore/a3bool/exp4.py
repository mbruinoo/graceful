# exp4: TB config, u1-set = [t, t+J-1]  or  [0,J] minus {x}.  Which are feasible?
import sys, time
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    row = []
    sets = [("int%d" % t, set(range(t, t + J))) for t in (1, 2, 3)]
    sets += [("miss%d" % x, set(range(J + 1)) - {x}) for x in range(J)]
    for name, U in sets:
        if (sum(U) * 4 - 2 * J * J + 3 * J) < J: continue      # sum e >= J
        t = time.time()
        r = solve_sat(J, J, [1] * J, setpin={"u1": U}, solver="cadical195", secs=secs)
        row.append((name, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1)))
    print(J, row, flush=True)
