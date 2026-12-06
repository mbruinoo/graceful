# halved residual problem P(k): hubs A=[k+1,2k-2] (1 leaf), c=2k+1 (2 leaves), U=[2k+3,3k] (1 leaf);
# leaves S=[1,k-1], T={3k+1}+[3k+3,4k]; lengths [1,2k] minus {3, 2k-1}.  Maximize regular pairs (t,t'),(t+1,t'-1).
import sys
from ortools.sat.python import cp_model
def run(k, secs=30, fix=()):
    hubs = list(range(k+1, 2*k-1)) + [2*k+1] + list(range(2*k+3, 3*k+1))
    need = {h: 1 for h in hubs}; need[2*k+1] = 2
    leaves = list(range(1, k)) + [3*k+1] + list(range(3*k+3, 4*k+1))
    Ls = [l for l in range(1, 2*k+1) if l not in (3, 2*k-1)]
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x) == need[h])
    for f in leaves: md.AddExactlyOne(x[h, f] for h in hubs if (h, f) in x)
    for l in Ls: md.AddExactlyOne(x[e] for e in x if abs(e[0]-e[1]) == l)
    for e in fix:
        if e not in x: return None
        md.Add(x[e] == 1)
    reg = []
    for (h, f) in x:
        if (h+1, f-1) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+1, f-1]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st)
    return s.ObjectiveValue(), sorted((h, f) for (h, f) in x if s.Value(x[h, f]))
if __name__ == "__main__":
    for k in map(int, sys.argv[1:]):
        r = run(k)
        if isinstance(r, str) or r is None: print(k, r); continue
        print(k, 'reg', r[0], ' '.join('%d>%d(%d)' % (h-k, f-k, f-h) for h, f in r[1]), flush=True)
