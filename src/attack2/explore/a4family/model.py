# model.py -- CP-SAT model for A = 4, q = 1 core data with every leaf on the hub's side (s = J).
# Stem i: top u1 < u3, bottom b2 < b4 (hub), leaf bf (bottom), offset d.
#   top {u1,u3} = [0,2J-1]; bottom {b2,b4,bf} = [1,3J]; |b4-bf| = [1,J];
#   co-lengths u1, u1+b2, b2+u3, u3+b4 = [0,4J-1]; d = [J+1,2J]; b4+d = [3J+1,4J].
# Ansatz hooks: a callback extra(md, V, J) may add constraints.
from ortools.sat.python import cp_model

def build(J, extra=None):
    md = cp_model.CpModel()
    V = []
    for i in range(J):
        v = dict(u1=md.NewIntVar(0, 2*J-1, f"u1_{i}"), u3=md.NewIntVar(0, 2*J-1, f"u3_{i}"),
                 b2=md.NewIntVar(1, 3*J, f"b2_{i}"), b4=md.NewIntVar(1, 3*J, f"b4_{i}"),
                 bf=md.NewIntVar(1, 3*J, f"bf_{i}"), d=md.NewIntVar(J+1, 2*J, f"d_{i}"))
        V.append(v)
    md.AddAllDifferent([v[k] for v in V for k in ("u1", "u3")])
    md.AddAllDifferent([v[k] for v in V for k in ("b2", "b4", "bf")])
    md.AddAllDifferent([v["d"] for v in V])
    def perm(exprs, lo, hi, name):
        ys = []
        for j, e in enumerate(exprs):
            y = md.NewIntVar(lo, hi, f"{name}{j}"); md.Add(y == e); ys.append(y)
        md.AddAllDifferent(ys)
        return ys
    co = []
    for i, v in enumerate(V):
        co += [v["u1"], v["u1"] + v["b2"], v["b2"] + v["u3"], v["u3"] + v["b4"]]
    CO = perm(co, 0, 4*J-1, "co")
    SL = perm([v["b4"] + v["d"] for v in V], 3*J+1, 4*J, "sl")
    L = []
    for i, v in enumerate(V):
        md.Add(v["u3"] > v["u1"]); md.Add(v["b4"] > v["b2"])
        l = md.NewIntVar(1, J, f"l{i}"); md.AddAbsEquality(l, v["b4"] - v["bf"]); L.append(l)
        v["l"] = l
        v["co"] = CO[4*i:4*i+4]
        v["sl"] = SL[i]
    md.AddAllDifferent(L)
    if extra: extra(md, V, J)
    return md, V

def solve(J, extra=None, secs=60, workers=4, seed=0):
    md, V = build(J, extra)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs
    s.parameters.num_workers = workers; s.parameters.random_seed = seed
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "timeout"
    return [{k: s.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "bf", "d")} for v in V]

def to_core(J, sol):
    return dict(J=J, A=4, q=1, tau=2, beta=3,
                core=[([v["u1"], v["b2"], v["u3"], v["b4"]], [(True, v["bf"])], v["d"]) for v in sol])
