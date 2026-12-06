import sys
from ortools.sat.python import cp_model
def run(J, secs, fixhigh=True):
    D = list(range(-(J - 2), J - 3, 2)) + [1, J - 3]
    H = sorted(2 * J + d for d in D)
    F = sorted(set(range(1, 4 * J + 1)) - set(H) - set(range(1, 2 * J, 2)))
    md = cp_model.CpModel(); n = len(H)
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= 2*n}
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == 2)
    for f in F: md.Add(sum(x[h, f] for h in H if (h, f) in x) == 1)
    for l in range(1, 2*n+1): md.Add(sum(x[k] for k in x if abs(k[0]-k[1]) == l) == 1)
    fix = []
    for h in range(J+2, 2*J-1, 2): fix.append((h, 2*J-h))
    if fixhigh:
        for h in range(2*J+2, 3*J-3, 2): fix += [(h, 6*J-3-h), (h, 6*J+2-h)]
    if len(sys.argv) < 0: fix += [(2*J, 4*J-3), (2*J, 4*J-1), (3*J-3, 3*J-2), (3*J-3, 3*J), (2*J+1, 2*J+3)]
    for k in fix: md.Add(x[k] == 1)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    print(J, s.StatusName(r), flush=True)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for h in H:
            fs = sorted(f for f in F if (h, f) in x and s.Value(x[h, f]) and (h, f) not in fix)
            if fs: print('   hub %3d -> %s  len %s' % (h, fs, [f-h for f in fs]))
for J in map(int, sys.argv[2:]): run(J, float(sys.argv[1]))
