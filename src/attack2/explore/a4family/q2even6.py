import sys
from ortools.sat.python import cp_model
def run(J, secs):
    D = list(range(-(J - 2), J - 3, 2)) + [1, J - 3]
    H = sorted(2 * J + d for d in D)
    F = sorted(set(range(1, 4 * J + 1)) - set(H) - set(range(1, 2 * J, 2)))
    md = cp_model.CpModel(); n = len(H)
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= 2*n}
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == 2)
    for f in F: md.Add(sum(x[h, f] for h in H if (h, f) in x) == 1)
    for l in range(1, 2*n+1): md.Add(sum(x[k] for k in x if abs(k[0]-k[1]) == l) == 1)
    hook = {h: md.NewBoolVar("") for h in H if h % 2 == 0}
    md.Add(sum(hook.values()) == 1)
    for h in hook:
        md.Add(sum(x[h, f] for f in F if (h, f) in x and f % 2 == 1) == 1).OnlyEnforceIf(hook[h].Not())
    reg = []
    for (h, f) in x:
        if h % 2: continue
        for (h2, f2) in ((h+2, f-2), (h+2, f+2)):
            if (h2, f2) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h2, f2]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound(), flush=True)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
      for h in H:
        fs = sorted(f for f in F if (h, f) in x and s.Value(x[h, f]))
        print('   hub %3d -> %s  len %s  sum %s' % (h, fs, [f-h for f in fs], [f+h for f in fs]))
for J in map(int, sys.argv[2:]): run(J, float(sys.argv[1]))
