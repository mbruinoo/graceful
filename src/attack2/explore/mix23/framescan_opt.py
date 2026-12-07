"""For each m, look for a block in frame Phi with k = c(m) legs and E = m+v0 (v0 = 0,1,2,3)."""
import sys, time
sys.dont_write_bytecode = True
from framesat import solve
from emcheck import cfloor
from lift import to_legs
for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    k = cfloor(m); res = []
    for v0 in range(0, 4):
        E = m + v0; O = k - E
        if O < 1 or 2*m*(E+2*O) > (k-1)*(E+2*O)+E*O: continue
        t = time.time(); st, sol = solve(m, E, O, float(sys.argv[3]))
        res.append((v0, st, round(time.time()-t, 1)))
        if sol: print("   block", m, E, O, to_legs(m, *sol), flush=True)
    print(m, k, res, flush=True)
