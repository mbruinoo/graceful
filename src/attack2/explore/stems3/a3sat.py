# a3sat.py -- CP-SAT for A = 3 core data in the "one top leaf + one bottom leaf" form (q = 2, tau = 3, beta = 2),
# with the v1 block U1 = [0, J-1] and stem i having v1 co-label i.  Unknowns per stem i:
#   b2 (v2 label in [1,2J]), uh (hub co-label in [J,3J-1]), uf (top leaf co-label), bf (bottom leaf label),
#   d (progression offset in [J+1,2J]).
# Conditions (Lemma 1 of REPORT.md specialised):
#   top   : {uh} u {uf} = [J, 3J-1];  |uh - uf| = 1..J once;  uh + d = [3J, 4J-1] once
#   bottom: {b2} u {bf} = [1, 2J];    bf > b2
#   co    : {i + b2} u {uh + b2} u {uh + bf} = [J, 4J-1]
# Objective (optional): regularity = number of i whose 5-tuple is affine on (i-s, i, i+s) for some s in D.
import sys
from ortools.sat.python import cp_model

def model(J, D=(1, 2), objective=True, extra=None):
    md = cp_model.CpModel()
    V = {}
    for i in range(J):
        V[i] = dict(b2=md.NewIntVar(1, 2 * J, ""), bf=md.NewIntVar(1, 2 * J, ""),
                    uh=md.NewIntVar(J, 3 * J - 1, ""), uf=md.NewIntVar(J, 3 * J - 1, ""),
                    d=md.NewIntVar(J + 1, 2 * J, ""))
    md.AddAllDifferent([V[i][k] for i in V for k in ("uh", "uf")])
    md.AddAllDifferent([V[i][k] for i in V for k in ("b2", "bf")])
    md.AddAllDifferent([V[i]["d"] for i in V])
    sl, sv, cv = [], [], []
    for i in V:
        v = V[i]
        md.Add(v["bf"] > v["b2"])
        L = md.NewIntVar(1, J, ""); md.AddAbsEquality(L, v["uh"] - v["uf"]); sl.append(L)
        e = md.NewIntVar(3 * J, 4 * J - 1, ""); md.Add(e == v["uh"] + v["d"]); sv.append(e)
        for expr in (i + v["b2"], v["uh"] + v["b2"], v["uh"] + v["bf"]):
            c = md.NewIntVar(J, 4 * J - 1, ""); md.Add(c == expr); cv.append(c)
    md.AddAllDifferent(sl); md.AddAllDifferent(sv); md.AddAllDifferent(cv)
    reg = []
    for i in range(J):
        opts = []
        for s in D:
            if i - s < 0 or i + s >= J: continue
            b = md.NewBoolVar("")
            for k in ("b2", "bf", "uh", "uf", "d"):
                md.Add(V[i + s][k] - V[i][k] == V[i][k] - V[i - s][k]).OnlyEnforceIf(b)
            opts.append(b)
        if opts:
            r = md.NewBoolVar(""); md.AddBoolOr(opts).OnlyEnforceIf(r); reg.append(r)
    if extra: extra(md, V)
    if objective: md.Maximize(sum(reg))
    return md, V

def solve(J, secs=60, **kw):
    md, V = model(J, **kw)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [{k: s.Value(V[i][k]) for k in V[i]} for i in range(J)], s.ObjectiveValue() if kw.get("objective", True) else 0

def to_core(J, sol):
    """convert to coresat-style core (path co/label/co, leaves, d)."""
    return dict(J=J, A=3, q=2, tau=3, beta=2, sig=1, kap=4,
                core=[([i, v["b2"], v["uh"]], [(True, v["uf"]), (False, v["bf"])], v["d"]) for i, v in enumerate(sol)])

if __name__ == "__main__":
    from coresat import realise
    from check3 import check
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    obj = not (len(sys.argv) > 3 and sys.argv[3] == "feas")
    r = solve(J, secs, objective=obj)
    if not isinstance(r, tuple): print(J, r); sys.exit()
    sol, o = r
    print(J, "regular", o)
    for i, v in enumerate(sol): print("  i=%2d b2=%3d bf=%3d uh=%3d uf=%3d d=%3d" % (i, v["b2"], v["bf"], v["uh"], v["uf"], v["d"]))
    C = to_core(J, sol)
    print("  check M=2..8:", set(check(J, 3, M, realise(C, M)) for M in range(2, 9)))
