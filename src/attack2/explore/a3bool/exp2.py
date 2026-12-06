# exp2: TB config, hubs h_i = 3J-2-2i (an AP of step 2), bottom leaves lb_i = g+i (so h+lb is an interval).
import sys, time
from bmodel import solve_sat
Js = [int(x) for x in sys.argv[1].split(",")]
for J in Js:
    row = []
    for g in range(1, J + 2):
        if (J * (J - 5 + 2 * g)) % 8: continue
        pin = {"h": {i: {3*J-2-2*i} for i in range(J)}, "lb": {i: {g+i} for i in range(J)}}
        t = time.time()
        r = solve_sat(J, J, [1]*J, pin=pin, solver="cadical195", secs=float(sys.argv[2]))
        row.append((g, r if not isinstance(r, dict) else "SAT", round(time.time()-t,1)))
    print(J, row, flush=True)
