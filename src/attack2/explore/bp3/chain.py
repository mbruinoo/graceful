# chain.py: BP_J with the bottom pairing fixed to the "full chain":
#   (1,2), P = {3,4,5} (shift 0), (6,8), (2i+1, 2i+4) for i = 3..J-2, Q = 2J-1 (shift 1).
# B = odds with 5 -> 6, so (II) is a fixed matching problem; (I) becomes: give the J-2 pairs
# distinct shifts from T \ {0,1} so that the translates tile M \ {3,4,5,2J} = {0,2} u [6, 2J-1].
import sys, time
from ortools.sat.python import cp_model
from bp import shifts, check_bp, match_B


def pairs(J):
    return [(1, 2), (6, 8)] + [(2 * i + 1, 2 * i + 4) for i in range(3, J - 1)]


def solve(J, secs=60, extra=None, pairs_fn=pairs, workers=4):
    T, mult = shifts(J)
    Tf = [t for t in T if t not in (0, 1)]
    Pp = pairs_fn(J)
    M = (set(range(0, 2 * J + 1)) - {1}) - {3, 4, 5, 2 * J}
    md = cp_model.CpModel(); a = {}
    for i, (b, l) in enumerate(Pp):
        for t in Tf:
            if b + t in M and l + t in M: a[i, t] = md.NewBoolVar("")
        md.AddExactlyOne([a[i, t] for t in Tf if (i, t) in a])
    for t in Tf: md.AddExactlyOne([a[i, t] for i in range(len(Pp)) if (i, t) in a])
    for v in M:
        md.AddExactlyOne([a[i, t] for (i, t) in a if Pp[i][0] + t == v or Pp[i][1] + t == v])
    if extra: extra(md, a, Pp, J)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt
    asg = {i: t for (i, t), v in a.items() if sv.Value(v)}
    part = {asg[i]: list(p) for i, p in enumerate(Pp)}
    part[0] = [3, 4, 5]; part[1] = [2 * J - 1]
    return part, dt


if __name__ == "__main__":
    for J in [int(x) for x in sys.argv[1].split(",")]:
        r, dt = solve(J, float(sys.argv[2]))
        if isinstance(r, str): print(J, r, round(dt, 1), flush=True); continue
        mb = match_B(J, [p[0] for p in r.values()])
        ok = check_bp(J, r, {t: mb[p[0]] for t, p in r.items()}) if mb else "nomatch"
        print(J, "SAT", round(dt, 1), ok, " ".join(str(r_t) for r_t in [t for t, p in sorted(r.items(), key=lambda kv: kv[1][0])]), flush=True)
