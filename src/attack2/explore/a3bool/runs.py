# runs.py -- "affine run" constraints: on a set of consecutive stems (delta order) each cell
# variable moves by a fixed slope from one stem to the next.  Offsets are left to the solver.
# slopes: dict name -> beta for names u1, b2, h, lt, lb (TB config: one lt, one lb per stem).
import itertools, sys, time, json
from bmodel import solve_sat, CNF, build, run_cnf, extract


def run_extra(runs):
    """runs: list of (indices, slopes)."""
    def f(E, X, info):
        for idx, sl in runs:
            for i, j in zip(idx, idx[1:]):
                for name, beta in sl.items():
                    A = X[(name, i)]; Bd = X[(name, j)]
                    for v, x in A.items():
                        E.clause([-x, Bd[v + beta]] if (v + beta) in Bd else [-x])
    return f


def scan(J, L, where, secs, sloperange=(-2, -1, 1, 2), split=False, sigma=1):
    names = ["u1", "b2", "h", "lt", "lb"]
    out = []
    for combo in itertools.product(sloperange, repeat=5):
        sl = dict(zip(names, combo))
        if sl["h"] == -sigma: continue
        if sl["u1"] + sl["b2"] == 0 or sl["b2"] + sl["h"] == 0 or sl["h"] + sl["lb"] == 0 or sl["lt"] == sl["h"]:
            continue
        span = sigma * (L - 1) + 1
        st = 0 if where == "lo" else J - span if where == "hi" else (J - span) // 2
        idx = list(range(st, st + span, sigma))
        sp = {"x2": set(range(2 * J)), "u1": set(range(2 * J)), "x3": set(range(2 * J, 4 * J))} if split else None
        r = solve_sat(J, J, [1] * J, setpin=sp, extra=run_extra([(idx, sl)]), solver="kissat404", secs=secs)
        if r is not None and r != "INF":
            out.append((combo, "SAT"))
        elif r is None:
            out.append((combo, "TO"))
    return out


if __name__ == "__main__":
    J = int(sys.argv[1]); L = int(sys.argv[2]); where = sys.argv[3]; secs = float(sys.argv[4])
    split = len(sys.argv) > 5 and sys.argv[5] == "split"
    sigma = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    sr = tuple(int(x) for x in sys.argv[7].split(",")) if len(sys.argv) > 7 else (-2, -1, 1, 2)
    t = time.time()
    res = scan(J, L, where, secs, split=split, sigma=sigma, sloperange=sr)
    print(J, L, where, split, "time %.0f" % (time.time() - t))
    for c, r in res: print(c, r)
