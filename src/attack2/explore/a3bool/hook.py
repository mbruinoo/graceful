# hook.py: A = 3 cores whose top layer is a shifted A = 2 hub-set solution (README Thm 20.6-20.8).
# Top coordinate = A2 cell + (J-1); u1 = [0, J-1]; delta = J + d.  Hub J (A2) gets two bottom leaves,
# hub J+1 (A2) two top leaves (hooked families, J = 2,3 mod 4).  The bottom is left to the solver.
import sys, time, json
sys.path.insert(0, "../allJ")
from coord_allj import fam
from bmodel import solve_sat

def top_pins(J):
    e, f, hooked = fam(J)
    pin = {"h": {}, "lt": {}}; tops = [None] * J
    for h, slot in e.items():
        d = slot - h; i = d - 1
        pin["h"][i] = {h + J - 1}
        lv = [x + J - 1 for x in f.get(h, [])]
        pin["lt"][i] = set(lv); tops[i] = len(lv)
    return pin, tops

if __name__ == "__main__":
    secs = float(sys.argv[2])
    for J in [int(x) for x in sys.argv[1].split(",")]:
        pin, tops = top_pins(J)
        t = time.time()
        r = solve_sat(J, J, tops, pin=pin, setpin={"u1": set(range(J))}, solver="kissat404", secs=secs)
        print(J, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
        if isinstance(r, dict): open(f"sol/hook_J{J}.json", "w").write(json.dumps(r))
