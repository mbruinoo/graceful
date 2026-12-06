# hook3: hook skeleton with x2 = u1 + b2 pinned to [J, 2J-1]  (i.e. b - w = [1, J] in A2 form).
import sys, time, json
from hook import top_pins
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    pin, tops = top_pins(J)
    sp = {"u1": set(range(J)), "x2": set(range(J, 2 * J))}
    t = time.time()
    r = solve_sat(J, J, tops, pin=pin, setpin=sp, solver="kissat404", secs=secs)
    print(J, "x2=[J,2J-1]", r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
    if isinstance(r, dict): open(f"sol/hook3_J{J}.json", "w").write(json.dumps(r))
