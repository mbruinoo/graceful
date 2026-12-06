# exp12: TB + split + L "long" stems (e = 3): bottom blocks {(a,a+3),(a+1,a+2)} at a = 1+4j,
# x-blocks {(w,w+3),(w+1,w+2)} at w = 2J+4j (j < L); P12 nested (c, 2J-1-c) for c < J-2L,
# inner 4L cells free.  Everything else free.
import sys, time, json
from bmodel import solve_sat
from exp11 import pin_extra

def nested_extra(J, L, inner_free=True):
    base = pin_extra(J, [(1 + 4 * j, 1) for j in range(L)], [(2 * J + 4 * j, 1) for j in range(L)])
    def f(E, X, info):
        base(E, X, info)
        for i in range(J):
            B2 = X[("b2", i)]
            for c, xc in X[("u1", i)].items():
                if c < J - 2 * L:
                    b = 2 * J - 1 - 2 * c
                    E.clause([-xc, B2[b]] if b in B2 else [-xc])
    return f

if __name__ == "__main__":
    secs = float(sys.argv[2])
    for J in [int(x) for x in sys.argv[1].split(",")]:
        row = []
        for L in [int(x) for x in sys.argv[3].split(",")]:
            if L % 2: continue
            sp = {"x2": set(range(2 * J)), "u1": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))}
            t = time.time()
            r = solve_sat(J, J, [1] * J, setpin=sp, extra=nested_extra(J, L), solver="kissat404", secs=secs)
            row.append((L, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1)))
            if isinstance(r, dict): open(f"sol/exp12_J{J}_L{L}.json", "w").write(json.dumps(r))
        print(J, row, flush=True)
