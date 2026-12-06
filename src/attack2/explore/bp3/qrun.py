# qrun.py: one chain-quarter instance with (II), long time limit; saves the solution.
import sys, json
from quart import pins
from win import solve_win
J = int(sys.argv[1]); ds = tuple(int(a) for a in sys.argv[2].split(",")); rad = int(sys.argv[3]); secs = float(sys.argv[4])
P = pins(J, ds, rad, 3)
r, dt = solve_win(J, P, secs)
print(J, ds, rad, r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
if not isinstance(r, str):
    sh, wm = r
    json.dump(dict(J=J, ds=ds, rad=rad, sh={str(x): t for x, t in sh.items()}, wm={str(x): w for x, w in wm.items()}),
              open(f"q_{J}_{'_'.join(map(str, ds))}_{rad}.json", "w"))
