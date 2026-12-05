# Slot pairing only (M = 1 hooked): hubs h -> slots e in E = {J} u [J+2,2J], d = e-h in D = [1,J-1] u {J+1},
# all distinct; minimise number of blocks (nested runs (h+1, e-1)).  Then try to complete with a leaf pairing.
import sys
from ortools.sat.python import cp_model
from hsat1b import fmt
def slots(J, secs, maxblocks=None):
    md = cp_model.CpModel()
    E = [J] + list(range(J+2, 2*J+1)); D = list(range(1, J)) + [J+1]
    y = {(e-d, e): md.NewBoolVar("") for e in E for d in D if e-d >= 1}
    for e in E: md.AddExactlyOne([v for (a, b), v in y.items() if b == e])
    for d in D: md.AddExactlyOne([v for (a, b), v in y.items() if b-a == d])
    for h in range(1, 2*J): md.Add(sum(v for (a, b), v in y.items() if a == h) <= 1)
    starts = []
    for (h, e), v in y.items():
        nb = [y[q] for q in [(h-1, e+1)] if q in y]
        s = md.NewBoolVar(""); starts.append(s); md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return sorted(k for k, v in y.items() if s.Value(v)), s.ObjectiveValue(), r == cp_model.OPTIMAL
def leaves(J, H, secs):
    md = cp_model.CpModel(); L = list(range(1, 2*J)) + [2*J+1]; O = [c for c in L if c not in H]
    x = {(h, f): md.NewBoolVar("") for h in H for f in O if 1 <= abs(h-f) <= J}
    for f in O: md.AddExactlyOne([v for (a, b), v in x.items() if b == f])
    for h in H: md.AddExactlyOne([v for (a, b), v in x.items() if a == h])
    for d in range(1, J+1): md.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == d])
    starts = []
    for (h, c), v in x.items():
        nb = [x[q] for q in [(h-1, c+1), (h-1, c-1)] if q in x and (q[1] > q[0]) == (c > h)]
        s = md.NewBoolVar(""); starts.append(s); md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "none" if r == cp_model.INFEASIBLE else "unknown"
    return sorted(k for k, v in x.items() if s.Value(v)), s.ObjectiveValue(), r == cp_model.OPTIMAL
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        res = slots(J, secs)
        if not res: print(J, "no slots"); continue
        Q, ob, opt = res; H = sorted(h for h, e in Q)
        print(f"J={J} slot blocks={ob} opt={opt}: {fmt(Q)}\n  H={H}", flush=True)
        lr = leaves(J, H, secs)
        print("  leaves:", lr if isinstance(lr, str) else f"blocks={lr[1]} opt={lr[2]}: {fmt(lr[0])}", flush=True)
