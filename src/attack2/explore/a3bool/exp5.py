# exp5: TB, bottom leaves lb_i = g+i (bottom pairing copies the delta matching), hubs free.
import sys, time, json
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    row = []
    for g in range(1, J + 2):
        if (J * (J - 5 + 2 * g)) % 8: continue
        pin = {"lb": {i: {g + i} for i in range(J)}}
        t = time.time()
        r = solve_sat(J, J, [1] * J, pin=pin, solver="cadical195", secs=secs)
        row.append((g, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1)))
        if isinstance(r, dict): open(f"sol/exp5_J{J}_g{g}.json", "w").write(json.dumps(r))
    print(J, row, flush=True)
