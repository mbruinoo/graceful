# win.py: reduced CP-SAT model: cells with a pinned shift are fixed; only the free cells, free
# images and free shifts are variables.  (II) is modelled for the fibre minima, with w pinned on
# pinned dominoes by the bulk rule w = (b-1)/2 when that is legal.
import sys, time
from ortools.sat.python import cp_model
from bp import shifts, Sset, check_bp


def solve_win(J, P, secs=120, wrule=True, workers=4, extra=None, noII=False):
    T, mult = shifts(J)
    M = set(range(0, 2 * J + 1)) - {1}
    left = dict(mult)
    for x, t in P.items():
        left[t] -= 1
        M.discard(x + t)
    assert all(v >= 0 for v in left.values()), "pin over-uses a shift"
    Tf = [t for t in T if left[t] > 0]
    F = [x for x in range(1, 2 * J + 1) if x not in P]
    md = cp_model.CpModel(); z = {}
    for x in F:
        for t in Tf:
            if x + t in M: z[x, t] = md.NewBoolVar("")
        md.AddExactlyOne([z[x, t] for t in Tf if (x, t) in z])
    for v in M: md.AddExactlyOne([z[v - t, t] for t in Tf if (v - t, t) in z])
    for t in Tf: md.Add(sum(z[x, t] for x in F if (x, t) in z) == left[t])
    # pinned shifts must be fully pinned (fibre minimum known)
    pinned_full = [t for t in T if left[t] == 0]
    assert all(left[t] in (0, mult[t]) for t in T), "partially pinned shift"
    mn = {}
    for (x, t), v in z.items():
        mn[x, t] = md.NewBoolVar("")
        md.AddImplication(mn[x, t], v)
        for y in F:
            if y < x and (y, t) in z: md.AddBoolOr([mn[x, t].Not(), z[y, t].Not()])
    for t in Tf: md.AddExactlyOne([mn[x, t] for x in F if (x, t) in mn])
    S = set(Sset(J)); W = set(range(J))
    Bp = sorted(min(x for x in P if P[x] == t) for t in pinned_full)
    wfix = {}
    if wrule:
        for b in Bp:
            w = (b - 1) // 2
            if b % 2 == 1 and P.get(b + 1) == P[b] and b - w in S and w in W:
                wfix[b] = w; S.discard(b - w); W.discard(w)
    y = {}
    if not noII:
        for x in list(F) + [b for b in Bp if b not in wfix]:
            for w in W:
                if x - w in S: y[x, w] = md.NewBoolVar("")
            ys = [y[x, w] for w in W if (x, w) in y]
            if x in P: md.AddExactlyOne(ys)
            else: md.Add(sum(ys) == sum(mn[x, t] for t in Tf if (x, t) in mn))
        for w in W: md.AddExactlyOne([v for (x, ww), v in y.items() if ww == w])
        for s in S: md.AddExactlyOne([v for (x, w), v in y.items() if x - w == s])
    if extra: extra(md, z, mn, y)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt
    sh = dict(P)
    for (x, t), v in z.items():
        if sv.Value(v): sh[x] = t
    if noII: return (sh, None), dt
    wmap = dict(wfix)
    for (x, w), v in y.items():
        if sv.Value(v): wmap[x] = w
    part = {}
    for x in range(1, 2 * J + 1): part.setdefault(sh[x], []).append(x)
    wt = {t: wmap[p[0]] for t, p in part.items()}
    r = check_bp(J, part, wt)
    assert r is True, r
    return (sh, wmap), dt
