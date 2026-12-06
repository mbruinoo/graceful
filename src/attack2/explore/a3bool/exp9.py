# exp9: TB (+ split optional), U = [0,a-1] u {a+1, a+3, ..., } (J-a interleaved values).
import sys, time, json
from bmodel import solve_sat
secs = float(sys.argv[2]); split = sys.argv[3] == "split"
for J in [int(x) for x in sys.argv[1].split(",")]:
    row = []
    for a in range(J - 1, J // 3, -1):
        U = set(range(a)) | {a + 1 + 2 * j for j in range(J - a)}
        if sum(U) % 2: continue
        sp = {"u1": U}
        if split: sp.update({"x2": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))})
        t = time.time()
        r = solve_sat(J, J, [1] * J, setpin=sp, solver="kissat404", secs=secs)
        row.append((J - a, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1)))
        if isinstance(r, dict): open(f"sol/exp9_J{J}_a{a}.json", "w").write(json.dumps(r))
    print(J, row, flush=True)
