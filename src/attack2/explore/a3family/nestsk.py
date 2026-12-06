# nestsk.py -- Skolem sequences (0-based, [0,2n-1]) maximising nested structure p_{d+2} = p_d - 1.
import sys
from ortools.sat.python import cp_model
for n in map(int, sys.argv[2:]):
    m = cp_model.CpModel(); D = range(1, n + 1)
    p = {d: m.NewIntVar(0, 2 * n - 1 - d, "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    reg = []
    for d in range(1, n - 1):
        b = m.NewBoolVar(""); m.Add(p[d + 2] == p[d] - 1).OnlyEnforceIf(b); reg.append(b)
    m.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = float(sys.argv[1]); s.parameters.num_workers = 4
    r = s.Solve(m)
    print(n, s.StatusName(r), s.ObjectiveValue(), " ".join(f"{d}:{s.Value(p[d])}" for d in D))
