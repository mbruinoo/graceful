# winB.py: reduced model (only free cells are variables) with B pinned to B0 = odds with 5 -> 6.
# Pinned fibres must already be (min in B0, leaves not in B0, leaves after the min).
import time
from ortools.sat.python import cp_model
from bp import shifts, check_bp
from bq import B0, w0


def solve_winB(J, P, secs=60, workers=4):
    T, mult = shifts(J); Bs = set(B0(J))
    M = set(range(0, 2 * J + 1)) - {1}
    left = dict(mult)
    for x, t in P.items(): left[t] -= 1; M.discard(x + t)
    if any(v < 0 for v in left.values()): return "BADPIN", 0
    if any(left[t] not in (0, mult[t]) for t in T): return "PARTIAL", 0
    Tf = [t for t in T if left[t] > 0]
    F = [x for x in range(1, 2 * J + 1) if x not in P]
    md = cp_model.CpModel(); z = {}
    for x in F:
        for t in Tf:
            if x + t in M: z[x, t] = md.NewBoolVar("")
        md.AddExactlyOne([z[x, t] for t in Tf if (x, t) in z])
    for v in M: md.AddExactlyOne([z[v - t, t] for t in Tf if (v - t, t) in z])
    for t in Tf:
        md.Add(sum(z[x, t] for x in F if (x, t) in z) == left[t])
        md.AddExactlyOne([z[x, t] for x in F if x in Bs and (x, t) in z])
        for x in F:
            if x in Bs or (x, t) not in z: continue
            for y in F:
                if y in Bs and y > x and (y, t) in z: md.AddBoolOr([z[x, t].Not(), z[y, t].Not()])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt
    sh = dict(P)
    for (x, t), v in z.items():
        if sv.Value(v): sh[x] = t
    part = {}
    for x in range(1, 2 * J + 1): part.setdefault(sh[x], []).append(x)
    w = {t: w0(J, p[0]) for t, p in part.items()}
    r = check_bp(J, part, w); assert r is True, r
    return sh, dt
