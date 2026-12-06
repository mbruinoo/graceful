# model2.py -- CP-SAT model for A = 4, q = 2, both leaves on the hub's side (s = 2J).
# top {u1,u3} = [0,2J-1]; bottom {b2,b4,f1,f2} = [1,4J]; |b4-f| = [1,2J]; co u1,u1+b2,b2+u3,u3+b4 = [0,4J-1];
# d = [2J+1,3J]; b4+d = [4J+1,5J].
from ortools.sat.python import cp_model

def build(J, extra=None):
    md = cp_model.CpModel(); V = []
    for i in range(J):
        v = dict(u1=md.NewIntVar(0, 2*J-1, ""), u3=md.NewIntVar(0, 2*J-1, ""), b2=md.NewIntVar(1, 4*J, ""),
                 b4=md.NewIntVar(1, 4*J, ""), f1=md.NewIntVar(1, 4*J, ""), f2=md.NewIntVar(1, 4*J, ""),
                 d=md.NewIntVar(2*J+1, 3*J, ""))
        V.append(v)
    md.AddAllDifferent([v[k] for v in V for k in ("u1", "u3")])
    md.AddAllDifferent([v[k] for v in V for k in ("b2", "b4", "f1", "f2")])
    md.AddAllDifferent([v["d"] for v in V])
    co, L, SL = [], [], []
    for v in V:
        md.Add(v["u3"] > v["u1"]); md.Add(v["b4"] > v["b2"]); md.Add(v["f1"] < v["f2"])
        for e in (v["u1"], v["u1"] + v["b2"], v["b2"] + v["u3"], v["u3"] + v["b4"]):
            y = md.NewIntVar(0, 4*J-1, ""); md.Add(y == e); co.append(y)
        v["co"] = co[-4:]
        for f in ("f1", "f2"):
            l = md.NewIntVar(1, 2*J, ""); md.AddAbsEquality(l, v["b4"] - v[f]); L.append(l)
        sl = md.NewIntVar(4*J+1, 5*J, ""); md.Add(sl == v["b4"] + v["d"]); SL.append(sl)
    md.AddAllDifferent(co); md.AddAllDifferent(L); md.AddAllDifferent(SL)
    if extra: extra(md, V, J)
    return md, V

def solve(J, extra=None, secs=60, workers=4):
    md, V = build(J, extra)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "timeout"
    return [{k: s.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "f1", "f2", "d")} for v in V]

def to_core(sol):
    return [([g["u1"], g["b2"], g["u3"], g["b4"]], [(True, g["f1"]), (True, g["f2"])], g["d"]) for g in sol]
