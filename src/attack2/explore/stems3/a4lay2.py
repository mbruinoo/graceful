# a4lay2.py -- layered ansatz for A = 4 core data (q=1, tau=2, beta=3): stem i has u1 = i (c-v1 co-lengths [0,J-1]),
# v1-v2 co-lengths in [J,2J-1], v2-v3 in [2J,3J-1], v3-hub in [3J,4J-1]; everything else free.
#   python3 a4lay2.py J [secs]
import sys
from ortools.sat.python import cp_model
from verify_core import verify

def solve(J, secs=60, extra=None):
    md = cp_model.CpModel()
    V = [dict(u3=md.NewIntVar(J, 2 * J - 1, ""), b2=md.NewIntVar(1, 3 * J, ""), bh=md.NewIntVar(1, 3 * J, ""),
              bf=md.NewIntVar(1, 3 * J, ""), d=md.NewIntVar(J + 1, 2 * J, "")) for i in range(J)]
    md.AddAllDifferent([v["u3"] for v in V])
    md.AddAllDifferent([v[x] for v in V for x in ("b2", "bh", "bf")])
    md.AddAllDifferent([v["d"] for v in V])
    def perm(exprs, lo, hi):
        ys = []
        for e in exprs:
            y = md.NewIntVar(lo, hi, ""); md.Add(y == e); ys.append(y)
        md.AddAllDifferent(ys)
    perm([i + v["b2"] for i, v in enumerate(V)], J, 2 * J - 1)
    perm([v["u3"] + v["b2"] for v in V], 2 * J, 3 * J - 1)
    perm([v["u3"] + v["bh"] for v in V], 3 * J, 4 * J - 1)
    perm([v["bh"] + v["d"] for v in V], 3 * J + 1, 4 * J)
    L = []
    for v in V:
        md.Add(v["bh"] > v["b2"])
        l = md.NewIntVar(1, J, ""); md.AddAbsEquality(l, v["bh"] - v["bf"]); L.append(l)
    md.AddAllDifferent(L)
    if extra: extra(md, V)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [dict(u1=i, **{k: s.Value(x) for k, x in v.items()}) for i, v in enumerate(V)]

def core(J, sol):
    return dict(J=J, A=4, q=1, tau=2, beta=3,
                core=[([v["u1"], v["b2"], v["u3"], v["bh"]], [(True, v["bf"])], v["d"]) for v in sol])

if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    r = solve(J, secs)
    if not isinstance(r, list): print(J, r); sys.exit()
    print(J, verify(core(J, r)))
    for v in r: print("   u1=%(u1)3d b2=%(b2)3d u3=%(u3)3d bh=%(bh)3d bf=%(bf)3d d=%(d)3d" % v)
