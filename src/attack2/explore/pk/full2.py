# full P(k), reward adjacency (h+1,f-1) and (h+2,f-2); print maximal runs of either kind.
import sys
from ortools.sat.python import cp_model
sys.path.insert(0, '../a4even'); import resP
def run(k, secs, fix=(), up=None):
    hubs, need, leaves, Ls = resP.data(k)
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x) == need[h])
    for f in leaves: md.AddExactlyOne(x[h, f] for h in hubs if (h, f) in x)
    for l in Ls: md.AddExactlyOne(x[e] for e in x if abs(e[0]-e[1]) == l)
    for e in fix: md.Add(x[e] == 1)
    if up is not None:
        for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x and f > h) == up.get(h, 0))
    reg = []
    for (h, f) in x:
        for d, w in ((1, 2), (2, 1)):
            if (h+d, f-d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+d, f-d]); reg.append(w*b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted(e for e, v in x.items() if s.Value(v))
def rel(x, k):
    a, b = divmod(x, k)
    return '%dk%+d' % (a, b) if b <= k//2 else '%dk%+d' % (a+1, b-k)
def show(k, P):
    S = set(P); used = set()
    for e in sorted(P):
        if e in used: continue
        best = [e]
        for d in (1, 2):
            run = [e]
            while (run[-1][0]+d, run[-1][1]-d) in S and (run[-1][0]+d, run[-1][1]-d) not in used: run.append((run[-1][0]+d, run[-1][1]-d))
            if len(run) > len(best): best = run
        used.update(best); h0, f0 = best[0]; h1, f1 = best[-1]
        st = (best[1][0]-h0) if len(best) > 1 else 0
        print('   hubs %s..%s step %d c=%s  len %d..%d' % (rel(h0, k), rel(h1, k), st, rel(h0+f0, k), f0-h0, f1-h1))
if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        r = run(k, float(sys.argv[1])); print('k=%d' % k, r[0] if r else None)
        if r: show(k, r[1])
        sys.stdout.flush()
