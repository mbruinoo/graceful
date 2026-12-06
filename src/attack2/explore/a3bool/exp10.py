# exp10: TB + split + U = [0,J-2] u {J}  (t = 1; needs J = 2,3 mod 4).
import sys, time, json
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    U = set(range(J - 1)) | {J}
    sp = {"u1": U, "x2": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))}
    t = time.time()
    r = solve_sat(J, J, [1] * J, setpin=sp, solver="kissat404", secs=secs)
    print(J, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
    if isinstance(r, dict): open(f"sol/exp10_J{J}.json", "w").write(json.dumps(r))
