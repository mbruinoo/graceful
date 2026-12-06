# sk_struct.py -- Skolem sequence of order 8k on [0,16k-1] with left-end set P(k) (a3family design.py,
# version A), with an objective that rewards reflection runs (x,d) -> (x-1,d+2), to expose block structure.
import sys, json
sys.path.insert(0, "../a3family")
from ortools.sat.python import cp_model
from design import Pset


def solve(k, t, fix=None, obj=True):
    J = 8 * k; P = set(x for x in Pset(k) if x < 2 * J); R = set(range(2 * J)) - P
    assert len(P) == J
    m = cp_model.CpModel(); X = {}
    for d in range(1, J + 1):
        for x in P:
            if x + d in R and (not fix or d not in fix or fix[d] == x):
                X[d, x] = m.NewBoolVar("")
    for d in range(1, J + 1):
        m.AddExactlyOne([v for (dd, x), v in X.items() if dd == d])
    for x in P:
        m.AddExactlyOne([v for (dd, xx), v in X.items() if xx == x])
    for r in R:
        m.AddExactlyOne([v for (dd, xx), v in X.items() if xx + dd == r])
    if obj:
        C = []
        for (d, x), v in X.items():
            w = X.get((d + 2, x - 1))
            if w is not None:
                c = m.NewBoolVar(""); m.AddImplication(c, v); m.AddImplication(c, w); C.append(c)
        m.Maximize(sum(C))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 8
    st = s.Solve(m)
    if st not in (2, 4):
        return s.StatusName(st), None
    return s.StatusName(st), {d: x for (d, x), v in X.items() if s.Value(v)}


def blocks(sol):
    # group pairs into maximal runs (x,d),(x-1,d+2),...
    seen = set(); out = []
    for d in sorted(sol):
        if d in seen: continue
        x = sol[d]
        if sol.get(d - 2) == x + 1: continue
        run = [(x, d)]; seen.add(d)
        while sol.get(run[-1][1] + 2) == run[-1][0] - 1:
            run.append((run[-1][0] - 1, run[-1][1] + 2)); seen.add(run[-1][1])
        out.append(run)
    return out


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, sol = solve(k, t)
        print("k", k, st, flush=True)
        if sol:
            B = blocks(sol)
            print("  #blocks", len(B))
            for b in sorted(B, key=lambda b: b[0][1]):
                print("   left %d..%d right %d..%d diffs %d..%d len %d" % (b[0][0], b[-1][0], b[0][0] + b[0][1], b[-1][0] + b[-1][1], b[0][1], b[-1][1], len(b)))
            json.dump(sol, open("skA_k%d.json" % k, "w"))
