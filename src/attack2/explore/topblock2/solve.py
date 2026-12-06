"""CP-SAT search for top blocks of k legs of length 2 at offset m.
x-coordinates: label = m + x, x in [1,2k].  A leg is (inner u, outer v) with
|u-v| = m + w for the outer x-coordinate w of some (possibly the same) leg,
and (labels) v_lab < 2 u_lab.  Prints legs as (inner_label, outer_label)."""
import sys
from ortools.sat.python import cp_model

def solve(m, k, zigzag=False, extra=None, time=60, seed=0):
    n = 2*k
    M = cp_model.CpModel()
    e = {}
    for u in range(1, n+1):
        for v in range(1, n+1):
            if u == v: continue
            d = abs(u-v) - m
            if d < 1 or d > n or d == u or d == v and False: continue
            if not (m+v < 2*(m+u)): continue
            if zigzag and v > u: continue
            e[u, v] = M.NewBoolVar(f"e{u}_{v}")
    outer = {x: M.NewBoolVar(f"o{x}") for x in range(1, n+1)}
    for x in range(1, n+1):
        asin = [e[x, v] for v in range(1, n+1) if (x, v) in e]
        asout = [e[u, x] for u in range(1, n+1) if (u, x) in e]
        M.AddExactlyOne(asin + asout)
        M.Add(sum(asout) == outer[x])
        withd = [var for (u, v), var in e.items() if abs(u-v)-m == x]
        M.Add(sum(withd) == outer[x])
    if extra: extra(M, e, outer)
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = time
    S.parameters.num_workers = 4
    S.parameters.random_seed = seed
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        legs = sorted([(m+u, m+v) for (u, v), var in e.items() if S.Value(var)])
        return legs
    return None if r == cp_model.INFEASIBLE else "unknown"

if __name__ == "__main__":
    m, k = int(sys.argv[1]), int(sys.argv[2])
    z = len(sys.argv) > 3 and sys.argv[3] == "z"
    print(solve(m, k, zigzag=z))
