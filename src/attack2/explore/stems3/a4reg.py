# a4reg.py -- A = 4 uniform core (q=1, tau=2, beta=3), stems ordered by u1, maximise affine regularity.
#   python3 a4reg.py J secs [fixU1]     fixU1: u1 = i for i <= J-2 and u1 = J+4 for the last stem
import sys
from ortools.sat.python import cp_model
from verify_core import verify
K = ("u1", "b2", "u3", "bh", "bf", "d")
def model(J, fix=False, D=(1, 2)):
    md = cp_model.CpModel()
    V = [dict(u1=md.NewIntVar(0, 2 * J - 1, ""), u3=md.NewIntVar(0, 2 * J - 1, ""), b2=md.NewIntVar(1, 3 * J, ""),
              bh=md.NewIntVar(1, 3 * J, ""), bf=md.NewIntVar(1, 3 * J, ""), d=md.NewIntVar(J + 1, 2 * J, "")) for i in range(J)]
    md.AddAllDifferent([v[x] for v in V for x in ("u1", "u3")])
    md.AddAllDifferent([v[x] for v in V for x in ("b2", "bh", "bf")])
    md.AddAllDifferent([v["d"] for v in V])
    def perm(ex, lo, hi):
        ys = []
        for e in ex:
            y = md.NewIntVar(lo, hi, ""); md.Add(y == e); ys.append(y)
        md.AddAllDifferent(ys)
    perm([x for v in V for x in (v["u1"], v["u1"] + v["b2"], v["u3"] + v["b2"], v["u3"] + v["bh"])], 0, 4 * J - 1)
    perm([v["bh"] + v["d"] for v in V], 3 * J + 1, 4 * J)
    L = []
    for v in V:
        md.Add(v["bh"] > v["b2"]); md.Add(v["u3"] > v["u1"])
        l = md.NewIntVar(1, J, ""); md.AddAbsEquality(l, v["bh"] - v["bf"]); L.append(l)
    md.AddAllDifferent(L)
    for i in range(J - 1): md.Add(V[i]["u1"] < V[i + 1]["u1"])
    if fix:
        for i in range(J - 1): md.Add(V[i]["u1"] == i)
        md.Add(V[J - 1]["u1"] == J + 4)
    reg = []
    for i in range(J):
        opts = []
        for s in D:
            if i - s < 0 or i + s >= J: continue
            b = md.NewBoolVar("")
            for k in K[1:]: md.Add(V[i + s][k] - V[i][k] == V[i][k] - V[i - s][k]).OnlyEnforceIf(b)
            opts.append(b)
        if opts:
            r = md.NewBoolVar(""); md.AddBoolOr(opts).OnlyEnforceIf(r); reg.append(r)
    md.Maximize(sum(reg))
    return md, V
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]); fix = len(sys.argv) > 3
    md, V = model(J, fix)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): print(J, s.StatusName(r)); sys.exit()
    sol = [{k: s.Value(v[k]) for k in K} for v in V]
    C = dict(J=J, A=4, q=1, tau=2, beta=3, core=[([v["u1"], v["b2"], v["u3"], v["bh"]], [(True, v["bf"])], v["d"]) for v in sol])
    print(J, "regular", s.ObjectiveValue(), "bound", s.BestObjectiveBound(), verify(C))
    for v in sol: print("  u1=%(u1)3d b2=%(b2)3d u3=%(u3)3d bh=%(bh)3d bf=%(bf)3d d=%(d)3d" % v)
