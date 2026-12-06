# blocks.py -- P(k) (data as in ../a4even/resP.py) solved with CP-SAT maximising reflection adjacency;
# prints the solution as blocks (hub range -> leaf = c - h), coordinates relative to k.
import sys
from ortools.sat.python import cp_model
sys.path.insert(0, '../a4even'); import resP
def run(k, secs=60, seed=0, fix=()):
    hubs, need, leaves, Ls = resP.data(k)
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x) == need[h])
    for f in leaves: md.AddExactlyOne(x[h, f] for h in hubs if (h, f) in x)
    for l in Ls: md.AddExactlyOne(x[e] for e in x if abs(e[0]-e[1]) == l)
    for e in fix: md.Add(x[e] == 1)
    reg = []
    for (h, f) in x:
        if (h+1, f-1) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+1, f-1]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4; s.parameters.random_seed = seed
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted((h, f) for (h, f) in x if s.Value(x[h, f]))
def blocks(P):
    P = sorted(P); out = []; i = 0
    while i < len(P):
        j = i
        while j+1 < len(P) and P[j+1] == (P[j][0]+1, P[j][1]-1): j += 1
        out.append(P[i:j+1]); i = j+1
    return out
def rel(x, k):
    a, b = divmod(x, k)
    return '%dk%+d' % (a, b) if b <= k//2 else '%dk%+d' % (a+1, b-k)
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        r = run(k, secs)
        if r is None: print(k, 'none'); continue
        bl = blocks(r[1])
        print('k=%d %s blocks=%d' % (k, r[0], len(bl)))
        for b in bl:
            h0, f0 = b[0]; h1, f1 = b[-1]
            print('   hubs [%s,%s] c=%s  leaves [%s,%s]  len %d..%d' % (rel(h0,k), rel(h1,k), rel(h0+f0,k), rel(f1,k), rel(f0,k), f0-h0, f1-h1), flush=True)
