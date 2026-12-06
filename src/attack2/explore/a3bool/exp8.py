# exp8: TB, hubs = the interval [(3J-1)/2, (5J-3)/2] (J odd), with / without the split.
import sys, time, json
from bmodel import solve_sat
secs = float(sys.argv[2])
for J in [int(x) for x in sys.argv[1].split(",")]:
    row = []
    H = set(range((3 * J - 1) // 2, (3 * J - 1) // 2 + J))
    for split in (False, True):
        sp = {"h": H}
        if split: sp.update({"x2": set(range(2 * J)), "u1": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))})
        t = time.time()
        r = solve_sat(J, J, [1] * J, setpin=sp, solver="kissat404", secs=secs)
        row.append((split, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1)))
        if isinstance(r, dict): open(f"sol/exp8_J{J}_{int(split)}.json", "w").write(json.dumps(r))
    print(J, row, flush=True)
