"""Partition [m+1, m+2k] into quadruples {x, y, x+y, 2x+y} (x<y, a 2-cycle: legs
(2x+y, x) and (y, x+y)) and doubling pairs {b, 2b} (a loop: leg (2b, b))."""
import sys
from ortools.sat.python import cp_model
def solve(m, k, loops=True, time=30):
    lo, hi = m+1, m+2*k
    M = cp_model.CpModel(); items = []
    for x in range(lo, hi+1):
        for y in range(x+1, hi+1):
            if 2*x + y > hi: break
            items.append(((x, y, x+y, 2*x+y), M.NewBoolVar("")))
        if loops and 2*x <= hi:
            items.append(((x, 2*x), M.NewBoolVar("")))
    cover = {v: [] for v in range(lo, hi+1)}
    for t, var in items:
        for v in t: cover[v].append(var)
    for v in cover: M.AddExactlyOne(cover[v])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted(t for t, var in items if S.Value(var))
    return None if r == cp_model.INFEASIBLE else "unknown"
if __name__ == "__main__":
    lp = sys.argv[3] == "1"
    for m in range(1, int(sys.argv[1])+1):
        row = []
        for k in range(2*m+1, 2*m+int(sys.argv[2])):
            r = solve(m, k, lp, 20)
            row.append("." if r is None else ("?" if r == "unknown" else "Y"))
        print(m, "".join(row))
