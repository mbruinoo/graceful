# halved even-leaf pairing for J = 2k+1: hubs [k+1,3k+1], leaves [1,k] u [3k+2,4k+2], lengths 1..J,
# hub 2k+1 has two leaves, hub 2k+2 none, others one. Maximise anti-diagonal regularity.
import sys
from ortools.sat.python import cp_model
def run(k, secs):
    J = 2*k+1; H = list(range(k+1, 3*k+2)); F = list(range(1, k+1)) + list(range(3*k+2, 4*k+3))
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= J}
    cnt = {h: (2 if h == 2*k+1 else 0 if h == 2*k+2 else 1) for h in H}
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == cnt[h])
    for f in F: md.Add(sum(x[h, f] for h in H if (h, f) in x) == 1)
    for l in range(1, J+1): md.Add(sum(x[q] for q in x if abs(q[0]-q[1]) == l) == 1)
    reg = []
    for (h, f) in x:
        if (h+1, f-1) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+1, f-1]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for h in H:
            fs = [f for f in F if (h, f) in x and s.Value(x[h, f])]
            print('   hub %2d -> %s  len %s  h+f %s' % (h, fs, [abs(f-h) for f in fs], [h+f for f in fs]))
for k in map(int, sys.argv[2:]): run(k, float(sys.argv[1]))
