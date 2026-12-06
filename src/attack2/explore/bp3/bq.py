# bq.py: B pinned to B0 = odds with 5 -> 6 ((II) then holds by the zigzag formula), plus a
# reflected-quarter skeleton from qpat.py; windows of radius rad around quarter boundaries free.
import sys, itertools, time
from ortools.sat.python import cp_model
from m1 import model
from qpat import pins
from bp import check_bp


def B0(J):
    return [2 * i - 1 for i in range(1, J + 1) if i != 3] + [6]


def w0(J, b):
    """the zigzag matching of B0: returns w (s = b - w)."""
    if b == 1: return 0
    if b == 3: return 1
    if J % 2 == 1:
        if b == 6: return 2
        m, r = divmod(b, 4)
        return 2 * m + 2 if r == 3 else 2 * m - 1
    else:
        if b == 6: return 3
        m, r = divmod(b, 4)
        return 2 * m if r == 3 else 2 * m + 1


def solve(J, P, secs, workers=4):
    def ex(md, z, mn, J_, T):
        for x, t in P.items():
            if (x, t) in z: md.Add(z[x, t] == 1)
            else: md.AddBoolOr([])
    md, z, mn, T = model(J, Bpin=B0(J), extra=ex)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt
    part = {}
    for (x, t), v in z.items():
        if sv.Value(v): part.setdefault(t, []).append(x)
    part = {t: sorted(p) for t, p in part.items()}
    w = {t: w0(J, p[0]) for t, p in part.items()}
    assert check_bp(J, part, w) is True, check_bp(J, part, w)
    return part, dt


if __name__ == "__main__":
    J = int(sys.argv[1]); pat = sys.argv[2]; rad = int(sys.argv[3]); secs = float(sys.argv[4])
    for ds in itertools.product(range(-3, 4), repeat=4):
        P = pins(J, pat, ds, rad)
        if P is None: continue
        if any(x in (5, 6) or (x % 2 == 1) != (P.get(x + 1) == P[x] or P.get(x + 5) == P[x] or P.get(x + 3) == P[x]) for x in P if x % 2 == 1 and False): continue
        r, dt = solve(J, P, secs)
        if r != "INF": print(ds, len(P), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
