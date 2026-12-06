# m1.py -- CP-SAT model of (I) with options; used by the exploration scripts.
import sys, time
from ortools.sat.python import cp_model
from bp import shifts, Sset, check_bp, match_B


def model(J, Bpin=None, extra=None, noII=False):
    T, mult = shifts(J)
    M = set(range(0, 2 * J + 1)) - {1}
    md = cp_model.CpModel(); z = {}
    for x in range(1, 2 * J + 1):
        for t in T:
            if x + t in M: z[x, t] = md.NewBoolVar(f"z{x}_{t}")
    for x in range(1, 2 * J + 1): md.AddExactlyOne([z[x, t] for t in T if (x, t) in z])
    for v in M: md.AddExactlyOne([z[v - t, t] for t in T if (v - t, t) in z])
    for t in T: md.Add(sum(z[x, t] for x in range(1, 2 * J + 1) if (x, t) in z) == mult[t])
    mn = {}
    if Bpin is not None:
        Bs = set(Bpin)
        for t in T:
            md.AddExactlyOne([z[x, t] for x in Bs if (x, t) in z])
            for x in range(1, 2 * J + 1):
                if x in Bs or (x, t) not in z: continue
                for y in Bs:
                    if y > x and (y, t) in z: md.AddBoolOr([z[x, t].Not(), z[y, t].Not()])
    else:
        for (x, t), v in z.items():
            mn[x, t] = md.NewBoolVar("")
            md.AddImplication(mn[x, t], v)
            for y in range(1, x):
                if (y, t) in z: md.AddBoolOr([mn[x, t].Not(), z[y, t].Not()])
        for t in T: md.AddExactlyOne([mn[x, t] for x in range(1, 2 * J + 1) if (x, t) in mn])
        # (II) matching
        S = Sset(J); y = {}
        if noII: S = []
        for x in range(1, 2 * J + 1):
            for w in range(J):
                if x - w in S: y[x, w] = md.NewBoolVar("")
            if S: md.Add(sum(y[x, w] for w in range(J) if (x, w) in y) == sum(mn[x, t] for t in T if (x, t) in mn))
        for w in range(J if S else 0): md.AddExactlyOne([v for (x, ww), v in y.items() if ww == w])
        for s in S: md.AddExactlyOne([v for (x, w), v in y.items() if x - w == s])
        mn["y"] = y
    if extra: extra(md, z, mn, J, T)
    return md, z, mn, T


def solve(J, secs=60, Bpin=None, extra=None, workers=4, hint=None, noII=False):
    md, z, mn, T = model(J, Bpin, extra, noII)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt
    part = {}
    for (x, t), v in z.items():
        if sv.Value(v): part.setdefault(t, []).append(x)
    part = {t: sorted(p) for t, p in part.items()}
    if noII: return (part, None), dt
    if Bpin is None:
        w = {}
        for (x, ww), v in mn["y"].items():
            if sv.Value(v):
                t = [t for t in part if part[t][0] == x][0]; w[t] = ww
    else:
        mb = match_B(J, [p[0] for p in part.values()])
        if mb is None: return "NOMATCH", dt
        w = {t: mb[part[t][0]] for t in part}
    assert check_bp(J, part, w) is True, check_bp(J, part, w)
    return (part, w), dt


def show(J, part):
    sh = {x: t for t, p in part.items() for x in p}
    return " ".join(str(sh[x]) for x in range(1, 2 * J + 1))


if __name__ == "__main__":
    for J in [int(a) for a in sys.argv[1].split(",")]:
        r, dt = solve(J, float(sys.argv[2]))
        print(J, round(dt, 1), r if isinstance(r, str) else show(J, r[0]), flush=True)
