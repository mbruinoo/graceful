# CP-SAT: oriented Skolem sequences of order J maximising "local regularity":
# stem i counts if for some d in D, stems i-d, i, i+d have equal orientation and hubs in arithmetic progression.
import sys
from ortools.sat.python import cp_model
def model(J):
    md = cp_model.CpModel()
    h = {i: md.NewIntVar(1, 2*J, f"h{i}") for i in range(1, J+1)}
    U = {i: md.NewBoolVar(f"U{i}") for i in range(1, J+1)}
    f = {i: md.NewIntVar(1, 2*J, f"f{i}") for i in range(1, J+1)}
    for i in range(1, J+1):
        md.Add(h[i] + i >= J+1); md.Add(h[i] + i <= 2*J)
        md.Add(f[i] == h[i] - i).OnlyEnforceIf(U[i]); md.Add(f[i] == h[i] + i).OnlyEnforceIf(U[i].Not())
    md.AddAllDifferent([h[i] + i for i in range(1, J+1)])
    md.AddAllDifferent(list(h.values()) + list(f.values()))
    return md, h, U, f
def solve(J, secs=60, D=(1,2), extra=None, workers=4):
    md, h, U, f = model(J)
    reg = []
    for i in range(1, J+1):
        opts = []
        for d in D:
            if i-d < 1 or i+d > J: continue
            b = md.NewBoolVar("")
            md.Add(h[i+d] - h[i] == h[i] - h[i-d]).OnlyEnforceIf(b)
            md.Add(U[i+d] == U[i]).OnlyEnforceIf(b); md.Add(U[i-d] == U[i]).OnlyEnforceIf(b)
            opts.append(b)
        if opts:
            r = md.NewBoolVar(""); md.AddBoolOr(opts).OnlyEnforceIf(r); reg.append(r)
    if extra: extra(md, h, U, f)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {i: (s.Value(h[i]), 'U' if s.Value(U[i]) else 'L') for i in h}, s.ObjectiveValue(), r == cp_model.OPTIMAL
def show(J, sol):
    # print as a picture: cells 1..2J with stem index; hubs uppercase marker
    cells = {}
    for i, (hh, o) in sol.items():
        cells[hh] = f"{i}h"; cells[hh - i if o == 'U' else hh + i] = f"{i}{'u' if o=='U' else 'l'}"
    return " ".join(cells[c] for c in range(1, 2*J+1))
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    D = tuple(map(int, sys.argv[3].split(","))) if len(sys.argv) > 3 else (1, 2)
    sol, obj, opt = solve(J, secs, D)
    print(f"J={J} regular={obj}/{J} opt={opt}")
    print(" ".join(f"{i}:{sol[i][0]}{sol[i][1]}" for i in sorted(sol)))
    print("cells:", show(J, sol))
