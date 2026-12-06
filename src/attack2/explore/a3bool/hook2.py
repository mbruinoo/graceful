# hook2: hook skeleton (Family 4 top) + extra structure on the bottom puzzle.
import sys, time, json
from hook import top_pins
from bmodel import solve_sat

def e1_extra(tops):
    def f(E, X, info):
        J = info["J"]
        for i in range(J):
            if tops[i] != 1: continue
            LB = X[("lb", i)]
            for b, xb in X[("b2", i)].items():
                E.clause([-xb, LB[b + 1]] if b + 1 in LB else [-xb])
    return f

def x2_extra(J):
    def f(E, X, info):
        pass
    return f

if __name__ == "__main__":
    secs = float(sys.argv[2]); mode = sys.argv[3]
    for J in [int(x) for x in sys.argv[1].split(",")]:
        pin, tops = top_pins(J)
        sp = {"u1": set(range(J))}
        if "x2" in mode: sp["x2"] = set(range(J, 2 * J - 1)) | {2 * J}
        ex = e1_extra(tops) if "e1" in mode else None
        t = time.time()
        r = solve_sat(J, J, tops, pin=pin, setpin=sp, extra=ex, solver="kissat404", secs=secs)
        print(J, mode, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
        if isinstance(r, dict): open(f"sol/hook2_{mode}_J{J}.json", "w").write(json.dumps(r))
