"""Bottom surgery: from E(m+1, u) (offset m+1, k' = 4m+6+2u legs, labels [m+2, m+1+2k'])
to a block at offset m with k'+1 legs (labels [m+1, m+2+2k']): keep as many E legs as possible."""
import sys
sys.path.insert(0, '../window')
from core import model, check
from even import E_legs
from ortools.sat.python import cp_model

def run(m, u, T=60, workers=1):
    legsE = E_legs(m+1, u); kp = len(legsE); k = kp+1
    M, e, o = model(m, k)
    keep = []
    for (uu, v) in legsE:
        d = abs(v-uu); s = 1 if uu > v else -1
        if (v, d, s) in e: keep.append(e[v, d, s])
    M.Maximize(sum(keep))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    legs = sorted((v+s*d, v) for (v, d, s), var in e.items() if S.Value(var))
    assert check(m, k, legs)
    old = set(legsE); new = set(legs)
    return kp, r == cp_model.OPTIMAL, sorted(old - new), sorted(new - old)

if __name__ == '__main__':
    m0, m1, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    for m in range(m0, m1+1):
        for u in range(0, m-2):
            r = run(m, u, T)
            if r is None: print(m, u, 'none', flush=True); continue
            kp, opt, rem, add = r
            print(f"m {m} u {u} k {kp+1} {'opt' if opt else 'feas'} removed {len(rem)} {rem} added {add}", flush=True)
