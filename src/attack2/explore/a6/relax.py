# relax.py -- which constraint kills the u-block layered A=6 skeleton?  Drop (S) and test the bottom partition.
import sys
from ortools.sat.python import cp_model
def run(J, q, useS):
    B = (3 + q) * J; s = q * J
    M = cp_model.CpModel()
    P = {n: [M.NewIntVar(0, J - 1, n + str(c)) for c in range(J)] for n in "rwz"}
    for n in P: M.AddAllDifferent(P[n])
    vals = []
    for k, n in enumerate("rwz", 1):
        for c in range(J):
            v = M.NewIntVar(1, B, ""); M.Add(v == k * J + P[n][c] - c); vals.append(v)
    M.AddAllDifferent(vals)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 30; S.parameters.num_workers = 2
    st = S.Solve(M)
    return S.StatusName(st), [S.Value(x) for x in vals] if st in (2, 4) else None
for J in range(3, 14):
    print(J, run(J, 2, False)[0], flush=True)
