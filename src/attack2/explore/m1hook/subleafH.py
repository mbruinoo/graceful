# Leaf pairing for a given hub set with some pairs fixed (min blocks); hub set from fixH.HS.
import sys
from ortools.sat.python import cp_model
from leafmin import fmtl
from fixH import HS
def run(J, H, fixed, secs, workers=4):
    md = cp_model.CpModel(); L = list(range(1, 2*J)) + [2*J+1]; O = [c for c in L if c not in H]
    x = {(h, f): md.NewBoolVar("") for h in H for f in O if 1 <= abs(h-f) <= J}
    for f in O: md.AddExactlyOne([v for (a, b), v in x.items() if b == f])
    for h in H: md.AddExactlyOne([v for (a, b), v in x.items() if a == h])
    for d in range(1, J+1): md.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == d])
    for p in fixed:
        if p not in x: return "fixed pair impossible %s" % (p,)
        md.Add(x[p] == 1)
    starts = []
    for (h, c), v in x.items():
        nb = [x[q] for q in [(h-1, c+1), (h-1, c-1)] if q in x and (q[1] > q[0]) == (c > h)]
        s = md.NewBoolVar(""); starts.append(s); md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "none" if r == cp_model.INFEASIBLE else "unknown"
    return f"blocks={s.ObjectiveValue()} opt={r == cp_model.OPTIMAL}: " + fmtl(sorted(k for k, v in x.items() if s.Value(v)))
def fx_e3a(J):
    k = J//2; r = (k-1)//2
    P = [(2*k+1, 4*k+1)]
    P += [(2*k+2+j, 4*k-j) for j in range(1, r+1)]
    P += [(3*k-i, 3*k+1+i) for i in range(0, r-1)]
    return P
def fx_e3b(J):
    k = J//2
    return [(k, 2*k+2)] + [(k+j, k-j) for j in range(1, k-3)]

def fx_e3c(J):
    k = J//2; r = (k-1)//2
    P = fx_e3a(J) + [(k, 2*k+2), (k+r+1, 3*k+r)]
    P += [(k+i, k-i) for i in range(1, r)]
    return P
if __name__ == "__main__":
    secs = float(sys.argv[1]); hn = sys.argv[2]; fx = sys.argv[3]
    for J in map(int, sys.argv[4:]):
        k = J//2
        print(f"J={J} k={k}", run(J, HS[hn](J, k), globals()["fx_" + fx](J), secs), flush=True)
