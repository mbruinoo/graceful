# Search for realisations of F(p,q) with a cut m such that the arcs crossing m are exactly the odd ones.
# Inserting a reversed block of length 2r at the cut then gives F(p, q+r).
import sys
from ortools.sat.python import cp_model
def solve_cut(p, q, m, time=20):
    D = 2*(p+q)
    vals = [s*(2*i) for i in range(1, p+1) for s in (1, -1)] + [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)]
    M = cp_model.CpModel(); x = {}
    for a in range(1, D+1):
        for v in vals:
            b = a + v
            if not (1 <= b <= D): continue
            crosses = (a <= m < b) or (b <= m < a)
            if crosses != (v % 2 != 0): continue
            x[a, v] = M.NewBoolVar("")
    for a in range(1, D+1): M.AddExactlyOne([x[k] for k in x if k[0] == a])
    for b in range(1, D+1): M.AddExactlyOne([x[k] for k in x if k[0] + k[1] == b])
    for v in vals: M.AddExactlyOne([x[k] for k in x if k[1] == v])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 8
    st = s.Solve(M)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        rho = [0]*D
        for (a, v), b in x.items():
            if s.Value(b): rho[a-1] = a + v
        return rho
    return s.StatusName(st)
if __name__ == "__main__":
    p = int(sys.argv[1]); Q = int(sys.argv[2])
    for q in range(1, Q+1):
        D = 2*(p+q); found = None
        for m in range(1, D):
            r = solve_cut(p, q, m, 10)
            if isinstance(r, list): found = (m, r); break
        print(p, q, found, flush=True)
