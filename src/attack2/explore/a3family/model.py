# model.py -- CP-SAT models of the A = 3 core conditions (README Lemma 22.1), with optional ansatz hooks.
# q = 2 form: stem (u1, b2, uh; uf top leaf, bf bottom leaf; delta).
# Conditions: {u1,uh,uf} = [0,3J-1]; {b2,bf} = [1,2J]; |uh-uf| = [1,J];
#   {u1, u1+b2, uh+b2, uh+bf} = [0,4J-1]; delta = [J+1,2J]; uh+delta = [3J,4J-1]; uh > u1; bf > b2.
from ortools.sat.python import cp_model


def q2_model(J, extra=None):
    m = cp_model.CpModel()
    V = {}
    for i in range(J):
        V[i] = dict(
            u1=m.NewIntVar(0, 3 * J - 1, f"u1_{i}"),
            b2=m.NewIntVar(1, 2 * J, f"b2_{i}"),
            uh=m.NewIntVar(J, 3 * J - 2, f"uh_{i}"),
            uf=m.NewIntVar(0, 3 * J - 1, f"uf_{i}"),
            bf=m.NewIntVar(1, 2 * J, f"bf_{i}"),
            d=m.NewIntVar(J + 1, 2 * J, f"d_{i}"),
        )
    S = [V[i] for i in range(J)]
    m.AddAllDifferent([v[k] for v in S for k in ("u1", "uh", "uf")])
    m.AddAllDifferent([v[k] for v in S for k in ("b2", "bf")])
    m.AddAllDifferent([v["d"] for v in S])
    sl = []
    co = []
    sm = []
    for i, v in enumerate(S):
        s = m.NewIntVar(3 * J, 4 * J - 1, f"sl{i}")
        m.Add(s == v["uh"] + v["d"])
        sl.append(s)
        for nm, expr in (("a", v["u1"]), ("b", v["u1"] + v["b2"]), ("c", v["uh"] + v["b2"]), ("e", v["uh"] + v["bf"])):
            c = m.NewIntVar(0, 4 * J - 1, f"co{nm}{i}")
            m.Add(c == expr)
            co.append(c)
        a = m.NewIntVar(1, J, f"sm{i}")
        m.AddAbsEquality(a, v["uh"] - v["uf"])
        sm.append(a)
        m.Add(v["uh"] > v["u1"])
        m.Add(v["bf"] > v["b2"])
    m.AddAllDifferent(sl)
    m.AddAllDifferent(co)
    m.AddAllDifferent(sm)
    if extra:
        extra(m, S, J)
    return m, S


def solve(m, S, t=60, workers=4, keys=("u1", "b2", "uh", "uf", "bf", "d")):
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = t
    s.parameters.num_workers = workers
    r = s.Solve(m)
    st = s.StatusName(r)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return st, [tuple(s.Value(v[k]) for k in keys) for v in S]
    return st, None
