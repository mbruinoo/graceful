"""CP-SAT: a block at offset m with k legs, optionally with prescribed splits and fixed legs.
Coordinates are absolute labels."""
import sys
from ortools.sat.python import cp_model

def solve(m, k, splits=(), fixed=(), forbid_labels=(), time=60, workers=4, zig=False, seed=0, edgefilter=None):
    lo, hi = m + 1, m + 2 * k
    M = cp_model.CpModel(); e = {}
    for u in range(lo, hi + 1):
        for v in range(lo, hi + 1):
            if u == v: continue
            x = abs(u - v)
            if x < lo or x > hi or x >= u: continue
            if zig and v > u: continue
            eq = (v, x, u) if v < u else (u, x, v)
            if any((eq[0] > T) + (eq[1] > T) != (eq[2] > T) for T in splits): continue
            if edgefilter and not edgefilter(u, v): continue
            e[u, v] = M.NewBoolVar("")
    for (u, v) in fixed:
        if (u, v) not in e: return None
        M.Add(e[u, v] == 1)
    byx = {}
    for (u, v), var in e.items(): byx.setdefault(abs(u - v), []).append(var)
    for z in range(lo, hi + 1):
        asin = [e[z, v] for v in range(lo, hi + 1) if (z, v) in e]
        asout = [e[u, z] for u in range(lo, hi + 1) if (u, z) in e]
        if not asin + asout: return None
        M.AddExactlyOne(asin + asout)
        M.Add(sum(byx.get(z, [])) == sum(asout))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted((u, v) for (u, v), var in e.items() if S.Value(var))
    return None if r == cp_model.INFEASIBLE else "unknown"

if __name__ == "__main__":
    m, k = int(sys.argv[1]), int(sys.argv[2])
    sp = [int(a) for a in sys.argv[3:]]
    print(solve(m, k, splits=sp))
