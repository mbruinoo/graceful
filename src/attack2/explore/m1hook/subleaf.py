# Leaf pairing with some pairs fixed (min blocks). Generic helper.
import sys
from ortools.sat.python import cp_model
from leafmin import H_of, fmtl
def run(J, fixed, secs, workers=4):
    md = cp_model.CpModel(); L = list(range(1, 2*J)) + [2*J+1]; H = H_of(J); O = [c for c in L if c not in H]
    x = {(h, f): md.NewBoolVar("") for h in H for f in O if 1 <= abs(h-f) <= J}
    for f in O: md.AddExactlyOne([v for (a, b), v in x.items() if b == f])
    for h in H: md.AddExactlyOne([v for (a, b), v in x.items() if a == h])
    for d in range(1, J+1): md.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == d])
    for p in fixed: md.Add(x[p] == 1)
    starts = []
    for (h, c), v in x.items():
        nb = [x[q] for q in [(h-1, c+1), (h-1, c-1)] if q in x and (q[1] > q[0]) == (c > h)]
        s = md.NewBoolVar(""); starts.append(s); md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "none" if r == cp_model.INFEASIBLE else "unknown"
    return f"blocks={s.ObjectiveValue()} opt={r == cp_model.OPTIMAL}: " + fmtl(sorted(k for k, v in x.items() if s.Value(v)))
def fix_even(J):
    k = J//2
    return [(2, 2*k+2), (2*k, 1), (2*k+1, 3), (2*k+4, 4*k+1)] + [(2*k+4+j, 4*k-j) for j in range(1, k-2)]
if __name__ == "__main__":
    secs = float(sys.argv[1]); mode = sys.argv[2]
    for J in map(int, sys.argv[3:]):
        print(f"J={J} k={J//2}", run(J, globals()["fix_" + mode](J), secs), flush=True)
