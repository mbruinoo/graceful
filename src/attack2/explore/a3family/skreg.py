# skreg.py -- Boolean Skolem model with left ends design.Pset(k); maximise nested pairs (d, x) & (d+2, x-1).
import sys, json
from ortools.sat.python import cp_model
from design import Pset


def solve(k, t, fix=None):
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
    if fix:
        for d, x in fix.items():
            m.Add(X[d, x] == 1)
    rew = []
    for (d, x), v in X.items():
        for (e, y) in ((d + 2, x - 1),):
            if (e, y) in X:
                b = m.NewBoolVar(""); m.AddImplication(b, v); m.AddImplication(b, X[e, y]); rew.append(b)
    m.Maximize(sum(rew))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    sol = {d: x for (d, x), v in X.items() if st in (2, 4) and s.Value(v)}
    return s.StatusName(st), s.ObjectiveValue() if sol else None, s.BestObjectiveBound() if sol else None, sol


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, ob, bd, sol = solve(k, t)
        print(k, st, ob, bd, flush=True)
        if sol:
            for par in (1, 0):
                print("  ", "odd" if par else "even", [(d, sol[d], sol[d] + d) for d in sorted(sol) if d % 2 == par])
