# gmodel.py -- CP-SAT model for A = 4, q = 1 core data with s same-side (bottom) leaves and J-s top leaves.
# Stem i: u1 < u3 (top), b2 < b4 (bottom, hub b4), leaf: bottom bf (same side) or top uf (> u3).
#   top {u1,u3,uf} = [0,3J-s-1]; bottom {b2,b4,bf} = [1,2J+s]; same-side lengths |b4-bf| = [1,s];
#   co-lengths u1, u1+b2, b2+u3, u3+b4, b4+uf = [0,5J-s-1]; d = [s+1,s+J]; b4+d = [2J+s+1,3J+s].
# Implemented with a single leaf coordinate x per stem and a side bool (top=True).
from ortools.sat.python import cp_model

def build(J, s, extra=None):
    md = cp_model.CpModel()
    T, B, K = 3*J - s, 2*J + s, 5*J - s
    V = []
    for i in range(J):
        v = dict(u1=md.NewIntVar(0, T-1, ""), u3=md.NewIntVar(0, T-1, ""),
                 b2=md.NewIntVar(1, B, ""), b4=md.NewIntVar(1, B, ""),
                 top=md.NewBoolVar(""), d=md.NewIntVar(s+1, s+J, ""))
        # leaf: top coordinate uf (if top) or bottom bf; we encode via separate vars with "dummy" values
        v["uf"] = md.NewIntVar(0, T-1 + J, "")   # dummy range T..T+J-1 when not top
        v["bf"] = md.NewIntVar(1, B + J, "")     # dummy range B+1..B+J when top
        V.append(v)
    for i, v in enumerate(V):
        md.Add(v["uf"] <= T-1).OnlyEnforceIf(v["top"]); md.Add(v["uf"] == T + i).OnlyEnforceIf(v["top"].Not())
        md.Add(v["bf"] <= B).OnlyEnforceIf(v["top"].Not()); md.Add(v["bf"] == B + 1 + i).OnlyEnforceIf(v["top"])
    md.Add(sum(v["top"] for v in V) == J - s)
    md.AddAllDifferent([v[k] for v in V for k in ("u1", "u3", "uf")])
    md.AddAllDifferent([v[k] for v in V for k in ("b2", "b4", "bf")])
    md.AddAllDifferent([v["d"] for v in V])
    co = []
    for i, v in enumerate(V):
        md.Add(v["u3"] > v["u1"]); md.Add(v["b4"] > v["b2"])
        md.Add(v["uf"] > v["u3"]).OnlyEnforceIf(v["top"])
        for e in (v["u1"], v["u1"] + v["b2"], v["b2"] + v["u3"], v["u3"] + v["b4"]):
            y = md.NewIntVar(0, K-1, ""); md.Add(y == e); co.append(y)
        y5 = md.NewIntVar(0, K-1 + J, ""); co.append(y5)
        md.Add(y5 == v["b4"] + v["uf"]).OnlyEnforceIf(v["top"]); md.Add(y5 == K + i).OnlyEnforceIf(v["top"].Not())
        v["co"] = co[-5:]
        l = md.NewIntVar(1, s + J, ""); v["l"] = l
        ab = md.NewIntVar(0, 3*J + 2*s, ""); md.AddAbsEquality(ab, v["b4"] - v["bf"])
        md.Add(l == ab).OnlyEnforceIf(v["top"].Not()); md.Add(l == s + 1 + i).OnlyEnforceIf(v["top"])
        md.Add(l <= s).OnlyEnforceIf(v["top"].Not())
        sl = md.NewIntVar(2*J + s + 1, 3*J + s, ""); md.Add(sl == v["b4"] + v["d"]); v["sl"] = sl
    md.AddAllDifferent(co)
    md.AddAllDifferent([v["l"] for v in V])
    md.AddAllDifferent([v["sl"] for v in V])
    if extra: extra(md, V, J, s)
    return md, V

def extract(solver, V):
    out = []
    for v in V:
        g = {k: solver.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "d")}
        if solver.Value(v["top"]): g["leaf"] = (False, solver.Value(v["uf"]))
        else: g["leaf"] = (True, solver.Value(v["bf"]))
        out.append(g)
    return out

def solve(J, s, extra=None, secs=60, workers=4):
    md, V = build(J, s, extra)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    r = sv.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "timeout"
    return extract(sv, V)

def to_core(J, sol):
    return dict(J=J, A=4, q=1, tau=None, beta=None,
                core=[([g["u1"], g["b2"], g["u3"], g["b4"]], [g["leaf"]], g["d"]) for g in sol])
