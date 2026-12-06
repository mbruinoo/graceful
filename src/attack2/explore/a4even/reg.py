# leaf pairing for B2 = odd [1,2J-1], H = 2*([k+1,3k-1]-{e}) + {o1,o2}; maximize "regular" neighbour pairs
import sys
from ortools.sat.python import cp_model
def run(J, e, o1, secs):
    k = J // 2; o2 = 2*J + 2*e - o1
    H = sorted([2*h for h in range(k+1, 3*k) if h != e] + [o1, o2])
    F = sorted(set(range(1, 4*J+1)) - set(H) - set(range(1, 2*J, 2)))
    md = cp_model.CpModel(); n = len(H)
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= 2*n}
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == 2)
    for f in F: md.Add(sum(x[h, f] for h in H if (h, f) in x) == 1)
    for l in range(1, 2*n+1): md.AddExactlyOne(x[kk] for kk in x if abs(kk[0]-kk[1]) == l)
    reg = []
    for (h, f) in x:
        for (h2, f2) in ((h+2, f-2), (h+2, f+2)):
            if (h2, f2) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h2, f2]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    print(J, (e-k, o1-2*J, o2-2*J), s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound(), flush=True)
    for h in H:
        fs = sorted(f for f in F if (h, f) in x and s.Value(x[h, f]))
        print('   hub %3d -> %s  len %s' % (h, fs, [f-h for f in fs]))
J = int(sys.argv[1]); secs = float(sys.argv[2])
for a in sys.argv[3:]:
    e, o1 = map(int, a.split(','))
    run(J, J//2 + e, 2*J + o1, secs)
