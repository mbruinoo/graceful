# residual halved pairings after the explicit part (see REPORT): P(k) for k even, P'(k) for k odd. Pure feasibility.
import sys, time
from ortools.sat.python import cp_model
def data(k):
    if k % 2 == 0:
        hubs = list(range(k+1, 2*k-1)) + [2*k+1] + list(range(2*k+3, 3*k+1))
        Ls = [l for l in range(1, 2*k+1) if l not in (3, 2*k-1)]
    else:
        hubs = list(range(k+1, 2*k)) + [2*k+1, 2*k+3] + list(range(2*k+5, 3*k+1))
        Ls = [l for l in range(2, 2*k+1) if l != 2*k-1]
    leaves = list(range(1, k)) + [3*k+1] + list(range(3*k+3, 4*k+1))
    need = {h: 1 for h in hubs}; need[2*k+1] = 2
    return hubs, need, leaves, Ls
def solve(k, secs=120, seed=0):
    hubs, need, leaves, Ls = data(k)
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    byh, byf = {}, {}
    for (h, f), b in x.items(): byh.setdefault(h, []).append(b); byf.setdefault(f, []).append(b)
    for h in hubs: md.Add(sum(byh[h]) == need[h])
    for f in leaves: md.AddExactlyOne(byf[f])
    byl = {}
    for e in x: byl.setdefault(abs(e[0]-e[1]), []).append(x[e])
    for l in Ls: md.AddExactlyOne(byl[l])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4; s.parameters.random_seed = seed
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return sorted(e for e, b in x.items() if s.Value(b))
if __name__ == "__main__":
    for k in map(int, sys.argv[1:]):
        t = time.time(); r = solve(k); print(k, 'ok' if r else 'FAIL', round(time.time()-t, 1), flush=True)
