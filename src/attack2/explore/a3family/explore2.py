# explore2.py -- layered q=2 core, minimise number of stems with bf != b2 + J.
import sys
from model import q2_model
from ortools.sat.python import cp_model
from explore1 import layered


def run(J, t):
    m, S = q2_model(J, layered)
    bad = []
    for v in S:
        b = m.NewBoolVar("")
        m.Add(v["bf"] == v["b2"] + J).OnlyEnforceIf(b.Not())
        bad.append(b)
    m.Minimize(sum(bad))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    sol = sorted(tuple(s.Value(v[k]) for k in ("b2", "bf", "u1", "uh", "uf", "d")) for v in S) if r in (2, 4) else None
    print(J, s.StatusName(r), s.ObjectiveValue() if sol else None, s.BestObjectiveBound(), sol, flush=True)


for J in map(int, sys.argv[2:]):
    run(J, float(sys.argv[1]))
