# exp7: TB + split (x1,x2 < 2J <= x3,x4) + u1-set = [0,J] minus {y}.
import sys, time, json
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    row = []
    for y in range(J + 1):
        U = set(range(J + 1)) - {y}
        if (4 * sum(U) - 2 * J * J + 3 * J) < J or sum(U) % 2: continue
        sp = {"x2": set(range(2 * J)), "u1": U, "x3": set(range(2 * J, 4 * J))}
        t = time.time()
        r = solve_sat(J, J, [1] * J, setpin=sp, solver="cadical195", secs=secs)
        row.append((y, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1)))
        if isinstance(r, dict): open(f"sol/exp7_J{J}_y{y}.json", "w").write(json.dumps(r))
    print(J, row, flush=True)
