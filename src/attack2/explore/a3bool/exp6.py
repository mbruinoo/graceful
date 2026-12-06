# exp6: TB, split co-lengths: x1,x2 in [0,2J-1]; x3,x4 in [2J,4J-1].
import sys, time, json
from bmodel import solve_sat
for J in [int(x) for x in sys.argv[1].split(",")]:
    t = time.time()
    sp = {"x2": set(range(2 * J)), "u1": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))}
    r = solve_sat(J, J, [1] * J, setpin=sp, solver=sys.argv[2])
    print(J, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
    if isinstance(r, dict): open(f"sol/exp6_J{J}.json", "w").write(json.dumps(r))
