"""CP-SAT: a top block at offset m with k legs and prescribed splits (absolute labels).
Returns legs, None (proved infeasible) or "unknown" (time limit).  Same model as topblock4/solve4.py."""
import sys, time as _t
from ortools.sat.python import cp_model

def solve(m, k, splits=(), time=60, workers=2, seed=0, hint=None, cuts=False):
    lo, hi = m + 1, m + 2 * k
    M = cp_model.CpModel(); e = {}
    for u in range(lo, hi + 1):
        for v in range(lo, hi + 1):
            if u == v: continue
            x = abs(u - v)
            if x < lo or x > hi or x >= u: continue
            eq = (v, x, u) if v < u else (u, x, v)
            if any((eq[0] > T) + (eq[1] > T) != (eq[2] > T) for T in splits): continue
            e[u, v] = M.NewBoolVar("")
    byx = {}
    for (u, v), var in e.items(): byx.setdefault(abs(u - v), []).append(var)
    for z in range(lo, hi + 1):
        asin = [e[z, v] for v in range(lo, hi + 1) if (z, v) in e]
        asout = [e[u, z] for u in range(lo, hi + 1) if (u, z) in e]
        if not asin + asout: return None, 0.0
        M.AddExactlyOne(asin + asout)
        M.Add(sum(byx.get(z, [])) == sum(asout))
    if cuts:   # redundant linear cuts: sum of outer labels = sum of second numbers; high-outer count per split
        M.Add(sum((abs(u - v) - v) * var for (u, v), var in e.items()) == 0)
        for T in splits:
            hiO = m + 2*k - T
            if hiO % 3 == 0: M.Add(sum(var for (u, v), var in e.items() if v > T) == hiO // 3)
    if hint:
        hs = set(map(tuple, hint))
        for key, var in e.items(): M.AddHint(var, key in hs)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    t0 = _t.time(); r = S.Solve(M); dt = _t.time() - t0
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted((u, v) for (u, v), var in e.items() if S.Value(var)), dt
    return (None if r == cp_model.INFEASIBLE else "unknown"), dt

if __name__ == "__main__":
    m, k, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    sp = [int(a) for a in sys.argv[4:] if a != 'cuts']
    import os
    r, dt = solve(m, k, splits=sp, time=tl, cuts='cuts' in sys.argv[4:], workers=int(os.environ.get('W', 2)))
    print(m, k, sp, "found" if isinstance(r, list) else r, round(dt, 1))
