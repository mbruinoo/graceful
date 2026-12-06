# generic leaf pairing: hubs H, leaf cells F, q leaves per hub, lengths exactly [1, q|H|]
import sys
from ortools.sat.python import cp_model
def pair(H, F, q, secs=30, extra=None):
    md = cp_model.CpModel(); n = len(H)
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= q*n}
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == q)
    for f in F: md.Add(sum(x[h, f] for h in H if (h, f) in x) == 1)
    for l in range(1, q*n+1): md.Add(sum(x[k] for k in x if abs(k[0]-k[1]) == l) == 1)
    if extra: extra(md, x)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "timeout"
    out = {h: [] for h in H}
    for (h, f), b in x.items():
        if s.Value(b): out[h].append(f)
    return out
if __name__ == "__main__":
    for k in range(1, int(sys.argv[1])+1):
        J = 2*k+1
        H = [J+1+2*j for j in range(J)]
        F = sorted(set(range(1, 4*J+1)) - set(H) - {2*i+1 for i in range(J)})
        r = pair(H, F, 2)
        print(J, r if isinstance(r, str) else 'ok', flush=True)
        if not isinstance(r, str):
            for h in H: print('   hub', h, 'leaves', r[h], 'lengths', [f-h for f in r[h]])
