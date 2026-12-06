# skbool.py -- Boolean (3-D matching) model: Skolem sequence of order 8k with left-end set design.Pset(k).
import sys, json
from ortools.sat.python import cp_model
from design import Pset


def solve(k, t):
    J = 8 * k; P = set(Pset(k)); R = set(range(2 * J)) - P
    m = cp_model.CpModel()
    X = {}
    for d in range(1, J + 1):
        for x in P:
            if x + d in R:
                X[d, x] = m.NewBoolVar("")
    for d in range(1, J + 1):
        m.AddExactlyOne([v for (dd, x), v in X.items() if dd == d])
    for x in P:
        m.AddExactlyOne([v for (dd, xx), v in X.items() if xx == x])
    for r in R:
        m.AddExactlyOne([v for (dd, xx), v in X.items() if xx + dd == r])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    sol = {d: x for (d, x), v in X.items() if st in (2, 4) and s.Value(v)}
    return s.StatusName(st), sol


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, sol = solve(k, t)
        print(k, st, flush=True)
        if sol:
            json.dump(sol, open(f"skolem_k{k}.json", "w"))
