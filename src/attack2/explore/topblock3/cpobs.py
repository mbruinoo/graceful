"""Observation run: for every h in a range and every 0 <= s <= h+1, find a solution of CP(h,s)
(CP-SAT feasibility), build the top blocks k = 2h+1+s and k = 4h+2-s from it (unified.py) and
check each block with two independent checkers (topblock2/check.py and deal replay)."""
import sys, time
sys.path.insert(0, "../topblock2")
from ortools.sat.python import cp_model
from check import check
from deal_check import replay
from frame import cp_target, is_cp
from unified import blocks_from_cp

def cp_solve(h, s, time_limit=120):
    n, T = cp_target(h, s)
    M = cp_model.CpModel(); x = {}
    for i in range(1, n+1):
        for j in range(1, n+1):
            if i + j in T: x[i, j] = M.NewBoolVar("")
    for i in range(1, n+1): M.AddExactlyOne([x[i, j] for j in range(1, n+1) if (i, j) in x])
    for j in range(1, n+1): M.AddExactlyOne([x[i, j] for i in range(1, n+1) if (i, j) in x])
    for v in T: M.AddExactlyOne([b for (i, j), b in x.items() if i + j == v])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time_limit; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {i: j for (i, j), b in x.items() if S.Value(b)}

if __name__ == "__main__":
    for h in range(int(sys.argv[1]), int(sys.argv[2])+1):
        t0 = time.time(); ks = set(); miss = []
        for s in range(0, h+2):
            sig = cp_solve(h, s)
            if sig is None or not is_cp(h, s, sig): miss.append(s); continue
            for k, L in blocks_from_cp(h, s, sig).items():
                assert check(h, k, L) is True and replay(h, L) is True
                ks.add(k)
        full = sorted(ks) == list(range(2*h+1, 4*h+3))
        print(f"m={h}: CP solved for s={'all' if not miss else 'all but ' + str(miss)}; blocks for all 2m+1<=k<=4m+2: {full} ({time.time()-t0:.0f}s)", flush=True)
