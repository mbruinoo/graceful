# a3reg.py -- A = 3 core data, uniform form (q = 2, tau = 3, beta = 2: each hub has one top core leaf and
# one bottom core leaf), stems indexed by the progression offset d_i = J + 1 + i.  Unknowns per stem:
#   u1 (v1 co-label), b2 (v2 label), uh (hub co-label), uf (top leaf co-label), bf (bottom leaf label).
# Conditions (Lemma 1 specialised; see REPORT.md):
#   top    {u1} u {uh} u {uf} = [0, 3J-1]          bottom {b2} u {bf} = [1, 2J]
#   small  |uh - uf| = 1..J once                    slot   uh + d = [3J, 4J-1] once
#   co     {u1} u {u1+b2} u {uh+b2} u {uh+bf} = [0, 4J-1]
#   order  uh > u1,  bf > b2
# Objective: number of stems whose tuple is affine on (i-s, i, i+s), s in D.
#   python3 a3reg.py J [secs] [feas]
import sys
from ortools.sat.python import cp_model
KEYS = ("u1", "b2", "uh", "uf", "bf")

def model(J, D=(1, 2), objective=True, extra=None):
    md = cp_model.CpModel(); V = {}
    for i in range(J):
        V[i] = dict(u1=md.NewIntVar(0, 3 * J - 1, ""), uh=md.NewIntVar(0, 3 * J - 1, ""),
                    uf=md.NewIntVar(0, 3 * J - 1, ""), b2=md.NewIntVar(1, 2 * J, ""), bf=md.NewIntVar(1, 2 * J, ""))
    md.AddAllDifferent([V[i][k] for i in V for k in ("u1", "uh", "uf")])
    md.AddAllDifferent([V[i][k] for i in V for k in ("b2", "bf")])
    sl, sv, cv = [], [], []
    for i, v in V.items():
        d = J + 1 + i
        md.Add(v["bf"] > v["b2"]); md.Add(v["uh"] > v["u1"])
        L = md.NewIntVar(1, J, ""); md.AddAbsEquality(L, v["uh"] - v["uf"]); sl.append(L)
        e = md.NewIntVar(3 * J, 4 * J - 1, ""); md.Add(e == v["uh"] + d); sv.append(e)
        for expr in (v["u1"], v["u1"] + v["b2"], v["uh"] + v["b2"], v["uh"] + v["bf"]):
            c = md.NewIntVar(0, 4 * J - 1, ""); md.Add(c == expr); cv.append(c)
    md.AddAllDifferent(sl); md.AddAllDifferent(sv); md.AddAllDifferent(cv)
    reg = []
    for i in range(J):
        opts = []
        for s in D:
            if i - s < 0 or i + s >= J: continue
            b = md.NewBoolVar("")
            for k in KEYS: md.Add(V[i + s][k] - V[i][k] == V[i][k] - V[i - s][k]).OnlyEnforceIf(b)
            opts.append(b)
        if opts:
            r = md.NewBoolVar(""); md.AddBoolOr(opts).OnlyEnforceIf(r); reg.append(r)
    if extra: extra(md, V)
    if objective: md.Maximize(sum(reg))
    return md, V

def solve(J, secs=60, workers=4, **kw):
    md, V = model(J, **kw)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [{k: s.Value(V[i][k]) for k in KEYS} for i in range(J)], (s.ObjectiveValue() if kw.get("objective", True) else 0), r == cp_model.OPTIMAL

def to_core(J, sol):
    return dict(J=J, A=3, q=2, tau=3, beta=2, sig=1, kap=4,
                core=[([v["u1"], v["b2"], v["uh"]], [(True, v["uf"]), (False, v["bf"])], J + 1 + i) for i, v in enumerate(sol)])

def show(J, sol):
    for i, v in enumerate(sol):
        print("  i=%2d d=%3d u1=%3d b2=%3d uh=%3d uf=%3d bf=%3d" % (i, J + 1 + i, v["u1"], v["b2"], v["uh"], v["uf"], v["bf"]))

if __name__ == "__main__":
    from coresat import realise
    from check3 import check
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    obj = not (len(sys.argv) > 3 and sys.argv[3] == "feas")
    r = solve(J, secs, objective=obj)
    if not isinstance(r, tuple): print(J, r); sys.exit()
    sol, o, opt = r
    print(J, "regular", o, "of", J - 2, "optimal" if opt else "")
    show(J, sol)
    print("  check M=2..8:", set(check(J, 3, M, realise(to_core(J, sol), M)) for M in range(2, 9)))
