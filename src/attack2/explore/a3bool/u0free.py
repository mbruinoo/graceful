# u0free: u1 = [0,J-1] (first co-length layer), s = J, leaf sides free per hub.
import sys, json, time
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    t = time.time(); r = solve_sat(J, J, None, setpin={"u1": set(range(J))}, solver="kissat404", secs=secs)
    print(J, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
    if isinstance(r, dict): json.dump(r, open(f"sol/u0free_J{J}.json", "w"))
