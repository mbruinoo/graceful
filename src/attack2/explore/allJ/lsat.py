# CP-SAT: "layered pairings" of order J (B = 1): slots e_i (perm of J+1..2J), hubs h_i = e_i - i distinct,
# first leaves f_i with |f_i - h_i| = l_i, (l_i) a permutation of 1..J, hubs+leaves = 1..2J.
# Objective: regularity (stem i counts if (e, h, f) are affine on i-d, i, i+d for some d in D).
import sys
from ortools.sat.python import cp_model
def solve(J, secs=60, D=(1, 2), extra=None, objective=True):
    md = cp_model.CpModel()
    e = {i: md.NewIntVar(J+1, 2*J, f"e{i}") for i in range(1, J+1)}
    h = {i: md.NewIntVar(1, 2*J, f"h{i}") for i in range(1, J+1)}
    f = {i: md.NewIntVar(1, 2*J, f"f{i}") for i in range(1, J+1)}
    l = {i: md.NewIntVar(1, J, f"l{i}") for i in range(1, J+1)}
    for i in e:
        md.Add(h[i] == e[i] - i); md.AddAbsEquality(l[i], f[i] - h[i])
    md.AddAllDifferent(list(e.values())); md.AddAllDifferent(list(l.values()))
    md.AddAllDifferent(list(h.values()) + list(f.values()))
    reg = []
    for i in range(1, J+1):
        opts = []
        for d in D:
            if i-d < 1 or i+d > J: continue
            b = md.NewBoolVar("")
            for X in (e, f):
                md.Add(X[i+d] - X[i] == X[i] - X[i-d]).OnlyEnforceIf(b)
            opts.append(b)
        if opts:
            r = md.NewBoolVar(""); md.AddBoolOr(opts).OnlyEnforceIf(r); reg.append(r)
    if extra: extra(md, e, h, f, l)
    if objective: md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {i: (s.Value(e[i]), s.Value(h[i]), s.Value(f[i])) for i in e}, (s.ObjectiveValue() if objective else 0), r == cp_model.OPTIMAL
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    res = solve(J, secs)
    if not res: print(J, "none"); sys.exit()
    sol, obj, opt = res
    print(f"J={J} regular={obj}/{J} opt={opt}")
    print("i:e,h,f  " + " ".join(f"{i}:{sol[i][0]},{sol[i][1]},{sol[i][2]}" for i in sorted(sol)))
