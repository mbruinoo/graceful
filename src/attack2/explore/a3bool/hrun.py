# hrun.py: on the hook skeleton (U = [0,J-1], top = shifted Thm 20.8 family, x2 = [J,2J-2] u {2J}),
# look for affine runs in HUB order: over consecutive hubs h, h+1, ..., the stem's u1, b2, lb move by
# fixed slopes.  scan(J, block, L): which slope triples are feasible.
import sys, time, json, itertools
from hook import top_pins
from bmodel import solve_sat
from runs import run_extra

def hub_order(J):
    pin, tops = top_pins(J)
    order = sorted(range(J), key=lambda i: min(pin["h"][i]))
    hubs = [min(pin["h"][i]) for i in order]
    return pin, tops, order, hubs

def blocks(J):
    """maximal runs of consecutive hubs among TB stems, as lists of stem indices"""
    pin, tops, order, hubs = hub_order(J)
    out = []; cur = []
    for i, h in zip(order, hubs):
        if tops[i] == 1 and cur and min(pin["h"][cur[-1]]) == h - 1: cur.append(i)
        else:
            if cur: out.append(cur)
            cur = [i] if tops[i] == 1 else []
    if cur: out.append(cur)
    return out

def solve_runs(J, runs, secs, x2=True):
    pin, tops = top_pins(J)
    sp = {"u1": set(range(J))}
    if x2: sp["x2"] = set(range(J, 2 * J - 1)) | {2 * J}
    return solve_sat(J, J, tops, pin=pin, setpin=sp, extra=run_extra(runs), solver="kissat404", secs=secs)

if __name__ == "__main__":
    J = int(sys.argv[1]); bi = int(sys.argv[2]); L = int(sys.argv[3]); secs = float(sys.argv[4])
    where = sys.argv[5] if len(sys.argv) > 5 else "lo"
    bl = blocks(J)
    print("blocks", [len(b) for b in bl], flush=True)
    B = bl[bi]
    idx = B[:L] if where == "lo" else B[-L:] if where == "hi" else B[(len(B) - L) // 2:(len(B) - L) // 2 + L]
    rng = (-3, -2, -1, 1, 2, 3)
    for su, sy, sl in itertools.product(rng, rng, rng):
        if su + sy == 0 or sy + 1 == 0 or sl + 1 == 0: continue
        t = time.time()
        r = solve_runs(J, [(idx, {"u1": su, "b2": sy, "lb": sl})], secs)
        if r != "INF":
            print((su, sy, sl), "SAT" if isinstance(r, dict) else "TO", round(time.time() - t, 1), flush=True)
