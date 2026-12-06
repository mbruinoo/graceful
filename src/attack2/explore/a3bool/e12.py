# e12: hook skeleton (+ x2 pin) with every TB stem's bottom pair of difference lb - b2 in a set E.
import sys, time, json
from hook import top_pins
from bmodel import solve_sat

def eset_extra(tops, Es):
    def f(E, X, info):
        J = info["J"]
        for i in range(J):
            if tops[i] != 1: continue
            LB = X[("lb", i)]
            for b, xb in X[("b2", i)].items():
                E.clause([-xb] + [LB[b + e] for e in Es if b + e in LB])
    return f

if __name__ == "__main__":
    secs = float(sys.argv[2]); Es = [int(x) for x in sys.argv[3].split(",")]
    x2 = len(sys.argv) <= 4 or sys.argv[4] != "nox2"
    for J in [int(x) for x in sys.argv[1].split(",")]:
        pin, tops = top_pins(J)
        sp = {"u1": set(range(J))}
        if x2: sp["x2"] = set(range(J, 2 * J - 1)) | {2 * J}
        t = time.time()
        r = solve_sat(J, J, tops, pin=pin, setpin=sp, extra=eset_extra(tops, Es), solver="kissat404", secs=secs)
        print(J, Es, x2, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
        if isinstance(r, dict): open(f"sol/e12_{'_'.join(map(str,Es))}_J{J}.json", "w").write(json.dumps(r))
