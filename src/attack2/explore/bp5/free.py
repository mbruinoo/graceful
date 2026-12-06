# free.py: R_J with B = B0 but FREE bottom pairing (minima = B0 \ {3, Q}, leaves = evens >= 8 plus 2),
# optional regularity objective.  P = {3,4,5} shift 0, Q shift 1 (Q chosen or fixed).
import sys, time, json
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../bp3"))
from ortools.sat.python import cp_model
from bp import shifts


def Fset(J):
    T, mult = shifts(J)
    return [t for t in T if t not in (0, 1)]


def build(J, G=15, Q=None, reward=(), extra=None, fix=()):
    F = Fset(J); N = 2 * J
    mins = [1, 6] + list(range(7, N, 2))
    leaves = [2] + list(range(8, N + 1, 2))
    M = set(range(0, N + 1)) - {1, 3, 4, 5}
    md = cp_model.CpModel()
    q = {b: md.NewBoolVar("") for b in mins if b + 1 in M and b >= 6}
    if Q is not None:
        for b in q: md.Add(q[b] == (1 if b == Q else 0))
    md.AddExactlyOne(q.values())
    y = {}
    for b in mins:
        for l in leaves:
            if l <= b or (l - b > G and (b, l) not in {(f[0], f[1]) for f in fix}): continue
            for t in F:
                if b + t in M and l + t in M: y[b, l, t] = md.NewBoolVar("")
    byb = {}; byl = {}; byt = {}; byv = {}
    for (b, l, t), v in y.items():
        byb.setdefault(b, []).append(v); byl.setdefault(l, []).append(v)
        byt.setdefault(t, []).append(v)
        byv.setdefault(b + t, []).append(v); byv.setdefault(l + t, []).append(v)
    for b in mins: md.Add(sum(byb.get(b, [])) + (q[b] if b in q else 0) == 1)
    for l in leaves: md.AddExactlyOne(byl[l])
    for t in F: md.AddExactlyOne(byt[t])
    for v in M: md.Add(sum(byv.get(v, [])) + (q[v - 1] if v - 1 in q else 0) == 1)
    # integer views
    Tv = {}; Gv = {}
    for b in mins:
        Tv[b] = md.NewIntVar(-J, J, ""); Gv[b] = md.NewIntVar(0, N, "")
        md.Add(Tv[b] == sum(t * v for (bb, l, t), v in y.items() if bb == b))
        md.Add(Gv[b] == sum((l - bb) * v for (bb, l, t), v in y.items() if bb == b))
    obj = []
    for (p, d) in reward:
        for b in mins:
            if b + p in Tv and b >= 7:
                z = md.NewBoolVar("")
                md.Add(Gv[b + p] == Gv[b]).OnlyEnforceIf(z)
                md.Add(Tv[b + p] == Tv[b] + d).OnlyEnforceIf(z)
                md.Add(Gv[b] > 0).OnlyEnforceIf(z); md.Add(Gv[b + p] > 0).OnlyEnforceIf(z)
                obj.append(z)
    if obj: md.Maximize(sum(obj))
    for (b, l, t) in fix: md.Add(y[b, l, t] == 1)
    if extra: extra(md, y, q, Tv, Gv, J)
    return md, y, q


def solve(J, secs=60, workers=4, **kw):
    md, y, q = build(J, **kw)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt
    prs = sorted((b, l, t) for (b, l, t), v in y.items() if sv.Value(v))
    Q = [b for b, v in q.items() if sv.Value(v)][0]
    return (prs, Q, sv.ObjectiveValue() if st else None), dt


def show(J, prs, Q):
    print("J", J, "Q", Q)
    for b, l, t in prs: print(f"  ({b:3d},{l:3d}) g={l-b:2d} t={t:4d} -> ({b+t},{l+t})")


if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2])
    rw = [tuple(int(a) for a in s.split(":")) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] else []
    r, dt = solve(J, secs, reward=rw)
    print(dt)
    if not isinstance(r, str): show(J, r[0], r[1]); print("obj", r[2])
    else: print(r)
