import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from ladder import model, legs_of
# H uppers, q_j = j+m+1 for j>=2 (index j=1..2h), q_1 free; solve p.
def run(m, h, tl):
    def ex(M, p, q, a, b, c):
        for i in range(h):
            I = h - i
            M.Add(a[i] == I); M.Add(b[i] == m + h + 2 * I)
            M.Add(c[i] == (h + I if I < h else 2 * m + 4 * h))
        for j in range(1, 2 * h): M.Add(q[j] == j + 1 + m + 1)
    M, V = model(m, h, ex)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    return S.StatusName(r), ([[S.Value(v) for v in vs] for vs in V] if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None)
for m in range(1, 9):
    for h in (m + 2, m + 4):
        st, v = run(m, h, 30)
        print(m, h, st, v[0] if v else "", v[1][0] if v else "", flush=True)
