# exp1: is u1 = [0,J-1] (as a set) possible?  TB config and free config.
import sys, time
from bmodel import solve_sat
for J in range(4, 14):
    row = []
    for s in [J] + [x for x in range(J-3, J+4) if x != J]:
        for tops in ([1]*J, None) if s == J else (None,):
            t = time.time()
            r = solve_sat(J, s, tops, setpin={"u1": set(range(J))}, solver="kissat404", secs=60)
            row.append((s, "tb" if tops else "free", r if not isinstance(r, dict) else "SAT", round(time.time()-t,1)))
    print(J, row, flush=True)
