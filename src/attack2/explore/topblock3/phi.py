"""Cross matching for the small-t design: bijection phi:[1,q-t] -> F={2,4,..,2t-2} U [2t,q]
with {|i-phi(i)|} = [t, q-1]."""
import sys
from ortools.sat.python import cp_model
def solve(q, t, time=20):
    D = list(range(1, q-t+1)); F = list(range(2, 2*t-1, 2)) + list(range(2*t, q+1))
    M = cp_model.CpModel(); x = {}
    for i in D:
        for f in F:
            if t <= abs(i-f) <= q-1: x[i, f] = M.NewBoolVar("")
    for i in D: M.AddExactlyOne([v for (a, b), v in x.items() if a == i])
    for f in F: M.AddExactlyOne([v for (a, b), v in x.items() if b == f])
    for d in range(t, q): M.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == d])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None if r == cp_model.INFEASIBLE else "?"
    return {a: b for (a, b), v in x.items() if S.Value(v)}
if __name__ == "__main__":
    for q in range(3, int(sys.argv[1])+1):
        row = ""
        for t in range(1, q):
            if 2*t - 1 > q: row += " "; continue
            r = solve(q, t, 10)
            row += "." if r is None else "?" if r == "?" else "Y"
        print(q, row, flush=True)
