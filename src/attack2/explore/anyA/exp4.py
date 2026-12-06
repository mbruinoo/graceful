# exp4.py -- unlayered cores, maximise the number of path co-lengths lying in their own layer.
import sys, coresat as S, core as C
from ortools.sat.python import cp_model
A, q, n_o, tmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
for J in map(int, sys.argv[5:]):
    m, c, leafv, dl, info = S.build(J, A, q, n_o=n_o, layered=False, c1_rev=False)
    ind = []
    for j in range(J):
        for k in range(1, A + 1):
            b = m.NewBoolVar("")
            co = c[j][k - 1] + c[j][k]
            m.Add(co >= (k - 1) * J).OnlyEnforceIf(b)
            m.Add(co <= k * J - 1).OnlyEnforceIf(b)
            ind.append(b)
    m.Maximize(sum(ind))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tmax; sv.parameters.num_workers = 4
    r = sv.Solve(m)
    print(A, q, n_o, J, sv.StatusName(r), sv.ObjectiveValue() if r in (2, 4) else None, sv.BestObjectiveBound(), "of", A * J)
    if r in (2, 4):
        for j in range(J):
            p = [sv.Value(c[j][k]) for k in range(A + 1)]
            co = [p[k - 1] + p[k] for k in range(1, A + 1)]
            lv = [(not sv.Value(o), (lambda cv: -1 - cv if cv < 0 else cv)(sv.Value(code))) for jj, l, code, v, o in leafv if jj == j]
            print("  path", p[1:], "co", co, "layer", [x // J for x in co], "leaves", lv, "delta", sv.Value(dl[j]))
    sys.stdout.flush()
