# skfeas.py -- is there a Skolem sequence of order 8k with left ends exactly design.Pset(k), S1' fixed, p_d < h_d?
import sys, json
from ortools.sat.python import cp_model
from design import Pset, skolem_fixed, hub


def solve(k, t, fixS1=True):
    J = 8 * k; P = Pset(k); SK = skolem_fixed(k) if fixS1 else {}; H = hub(k)
    m = cp_model.CpModel(); D = range(1, J + 1); p = {}
    for d in D:
        if d in SK:
            p[d] = m.NewConstant(SK[d])
        else:
            p[d] = m.NewIntVarFromDomain(cp_model.Domain.FromValues([x for x in P if x + d <= 2 * J - 1 and x < H[d]]), "")
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    return s.StatusName(r), ({d: s.Value(p[d]) for d in D} if r in (2, 4) else None)


if __name__ == "__main__":
    t = float(sys.argv[1]); fix = sys.argv[2] == "1"
    for k in map(int, sys.argv[3:]):
        st, sol = solve(k, t, fix)
        print(k, st, flush=True)
        if sol:
            with open(f"skolem_k{k}.json", "w") as fh:
                json.dump(sol, fh)
