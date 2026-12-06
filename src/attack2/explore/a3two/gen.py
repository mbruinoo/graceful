# gen.py -- general CP-SAT model for A = 3, q = 2 core data (Lemma 22.1), leaf sides free.
# Stems indexed by i; by default delta_i = s+1+i (symmetry break).  Hub on top.
# Coordinates: top u1, uh, top leaves; bottom b2, bottom leaves.  s = number of top (same-side) leaves.
import sys, json
from ortools.sat.python import cp_model

def model(J, s, extra=None, index="delta"):
    T = 2 * J + s; n = 2 * J - s; B = J + n; K = 3 * J + n
    md = cp_model.CpModel(); V = []
    for i in range(J):
        v = dict(u1=md.NewIntVar(0, T - 1, f"u1_{i}"), b2=md.NewIntVar(1, B, f"b2_{i}"),
                 uh=md.NewIntVar(J, min(3 * J - 2, T - 1), f"uh_{i}"), d=md.NewIntVar(s + 1, s + J, f"d_{i}"))
        v["x"] = [md.NewBoolVar(f"x_{i}_{l}") for l in range(2)]
        v["ut"] = [md.NewIntVar(0, T + 2 * J, f"ut_{i}_{l}") for l in range(2)]
        v["bt"] = [md.NewIntVar(1, B + 2 * J + 1, f"bt_{i}_{l}") for l in range(2)]
        V.append(v)
    tops, bots, lens, cos, ds, ps = [], [], [], [], [], []
    for i, v in enumerate(V):
        tops += [v["u1"], v["uh"]]; bots.append(v["b2"]); ds.append(v["d"])
        md.Add(v["uh"] > v["u1"])
        p = md.NewIntVar(T, T + J - 1, ""); md.Add(p == v["uh"] + v["d"]); ps.append(p)
        for e in (v["u1"], v["u1"] + v["b2"], v["uh"] + v["b2"]):
            c = md.NewIntVar(0, K - 1, ""); md.Add(c == e); cos.append(c)
        for l in range(2):
            x = v["x"][l]; tag = 2 * i + l
            md.Add(v["ut"][l] <= T - 1).OnlyEnforceIf(x); md.Add(v["ut"][l] == T + tag).OnlyEnforceIf(x.Not())
            md.Add(v["bt"][l] <= B).OnlyEnforceIf(x.Not()); md.Add(v["bt"][l] == B + 1 + tag).OnlyEnforceIf(x)
            md.Add(v["bt"][l] > v["b2"]).OnlyEnforceIf(x.Not())
            L = md.NewIntVar(1, s + 2 * J + 1, "")
            dd = md.NewIntVar(-3 * J, 3 * J, ""); md.Add(dd == v["uh"] - v["ut"][l]).OnlyEnforceIf(x)
            ad = md.NewIntVar(0, 3 * J, ""); md.AddAbsEquality(ad, dd)
            md.Add(L == ad).OnlyEnforceIf(x); md.Add(L <= s).OnlyEnforceIf(x)
            md.Add(L == s + 1 + tag).OnlyEnforceIf(x.Not()); md.Add(dd == 0).OnlyEnforceIf(x.Not())
            lens.append(L)
            c = md.NewIntVar(0, K + 2 * J, ""); md.Add(c == v["uh"] + v["bt"][l]).OnlyEnforceIf(x.Not())
            md.Add(c <= K - 1).OnlyEnforceIf(x.Not()); md.Add(c == K + tag).OnlyEnforceIf(x)
            cos.append(c); tops.append(v["ut"][l]); bots.append(v["bt"][l])
        md.Add(v["ut"][0] < v["ut"][1]).OnlyEnforceIf([v["x"][0], v["x"][1]])
        md.AddImplication(v["x"][1].Not(), v["x"][0].Not())  # leaf 0 top implies leaf1 top (order: bottom first)
    md.Add(sum(x for v in V for x in v["x"]) == s)
    for L in (tops, bots, lens, cos, ds, ps): md.AddAllDifferent(L)
    if index == "delta":
        for i, v in enumerate(V): md.Add(v["d"] == s + 1 + i)
    if extra: extra(md, V, dict(J=J, s=s, T=T, B=B, K=K, n=n))
    return md, V

def solve(J, s, secs=30, extra=None, index="delta", workers=4, hint=None):
    md, V = model(J, s, extra, index)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = secs; S.parameters.num_workers = workers
    r = S.Solve(md)
    if r == cp_model.INFEASIBLE: return "INF"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    out = []
    for v in V:
        leaves = []
        for l in range(2):
            if S.Value(v["x"][l]): leaves.append([True, S.Value(v["ut"][l])])
            else: leaves.append([False, S.Value(v["bt"][l])])
        out.append([[S.Value(v["u1"]), S.Value(v["b2"]), S.Value(v["uh"])], leaves, S.Value(v["d"])])
    return dict(J=J, A=3, q=2, core=out)

if __name__ == "__main__":
    sys.path.insert(0, "../stems3"); from coord_core import ok
    for J in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        res = []
        for s in range(0, 2 * J + 1):
            r = solve(J, s, float(sys.argv[3]))
            if isinstance(r, dict): assert all(ok(r, M) for M in range(2, 6)); res.append((s, "ok"))
            else: res.append((s, r))
        print(J, res, flush=True)
