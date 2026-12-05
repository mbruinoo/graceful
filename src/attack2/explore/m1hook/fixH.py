# Given a hub set H (as a function of J), find a min-block slot pairing and a min-block leaf pairing.
import sys
from ortools.sat.python import cp_model
from leafmin import fmtl
from slotmin import leaves
def slots_H(J, H, secs):
    md = cp_model.CpModel(); E = [J] + list(range(J+2, 2*J+1)); D = list(range(1, J)) + [J+1]
    y = {(h, e): md.NewBoolVar("") for h in H for e in E if e-h in D}
    for e in E: md.AddExactlyOne([v for (a, b), v in y.items() if b == e])
    for d in D: md.AddExactlyOne([v for (a, b), v in y.items() if b-a == d])
    for h in H: md.AddExactlyOne([v for (a, b), v in y.items() if a == h])
    starts = []
    for (h, e), v in y.items():
        nb = [y[q] for q in [(h-1, e+1)] if q in y]
        s = md.NewBoolVar(""); starts.append(s); md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "none" if r == cp_model.INFEASIBLE else "unknown"
    return f"blocks={s.ObjectiveValue()} opt={r == cp_model.OPTIMAL}: " + fmtl(sorted(k for k, v in y.items() if s.Value(v)))
HS = {
 "o1": lambda J, k: [k, k+1] + list(range(k+3, 3*k+2)),
 "o2": lambda J, k: [k-1] + list(range(k+2, 3*k+2)),
 "o3": lambda J, k: [k-2] + list(range(k+2, 3*k+1)) + [3*k+2],
 "e1": lambda J, k: [k-1, k] + [x for x in range(k+2, 3*k+1) if x != 2*k],
 "e2": lambda J, k: [k-2] + [x for x in range(k+1, 3*k+1) if x != 2*k],
 "f1": lambda J, k: [1, k] + list(range(k+3, 3*k+1)),
 "e3": lambda J, k: [x for x in range(k, 3*k+1) if x != 2*k+2],
}
if __name__ == "__main__":
    secs = float(sys.argv[1]); name = sys.argv[2]
    for J in map(int, sys.argv[3:]):
        k = J//2; H = HS[name](J, k); assert sum(H) == J*J-2 and len(set(H)) == J, (sum(H), J*J-2)
        print(f"J={J} k={k} H={name}\n  slots:", slots_H(J, H, secs), flush=True)
        if len(sys.argv) > 99: r = leaves(J, H, secs)
        else: continue
        print("  leaves:", r if isinstance(r, str) else f"blocks={r[1]} opt={r[2]}: {fmtl(r[0])}", flush=True)
