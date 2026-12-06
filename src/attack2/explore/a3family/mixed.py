# mixed.py -- mixed q = 1 core for A = 3 (one core leaf per hub, top or bottom), CP-SAT.
# Stem: u1 (top), b2 (bottom), uh (top hub), one leaf: top uf (same side) or bottom bf (opposite).
# s = number of top leaves.  T = 2J+s top cells [0,T-1]; B = 2J-s bottom cells [1,B];
# small |uh-uf| (top leaves) = [1,s]; co {u1, u1+b2, uh+b2, uh+bf} = [0, 4J-s-1];
# delta = [s+1, s+J]; uh+delta = [T, T+J-1]; uh > u1; bf > b2.
# Ansatz 'b2d': stem index d = 1..J has b2 = d and delta = s + d (so uh + d = [2J, 3J-1]).
import sys
from ortools.sat.python import cp_model


def build(J, s, b2d=True, topset=None):
    m = cp_model.CpModel()
    T, B, K = 2 * J + s, 2 * J - s, 4 * J - s
    st = []
    for i in range(J):
        v = dict(u1=m.NewIntVar(0, T - 1, ""), b2=m.NewIntVar(1, B, ""), uh=m.NewIntVar(0, T - 1, ""),
                 lf=m.NewIntVar(0, max(T, B), ""), top=m.NewBoolVar(""), d=m.NewIntVar(s + 1, s + J, ""))
        st.append(v)
        if b2d:
            m.Add(v["b2"] == i + 1)
            m.Add(v["d"] == s + i + 1)
        if topset is not None:
            m.Add(v["top"] == (1 if i in topset else 0))
    m.Add(sum(v["top"] for v in st) == s)
    # top cells: u1, uh, lf if top. Use exact-cover via boolean placement.
    topc = [[] for _ in range(T)]
    botc = [[] for _ in range(B + 1)]
    coc = [[] for _ in range(K)]
    smc = [[] for _ in range(s + 1)]
    slc = [[] for _ in range(J)]

    def place(cells, expr, lo, hi, cond=None):
        for c in range(lo, hi + 1):
            b = m.NewBoolVar("")
            m.Add(expr == c).OnlyEnforceIf(b)
            m.Add(expr != c).OnlyEnforceIf(b.Not())
            if cond is not None:
                bb = m.NewBoolVar("")
                m.AddBoolAnd([b, cond]).OnlyEnforceIf(bb)
                m.AddBoolOr([b.Not(), cond.Not()]).OnlyEnforceIf(bb.Not())
                cells[c - lo].append(bb)
            else:
                cells[c - lo].append(b)

    for v in st:
        nt = v["top"].Not()
        place(topc, v["u1"], 0, T - 1)
        place(topc, v["uh"], 0, T - 1)
        place(topc, v["lf"], 0, T - 1, v["top"])
        place(botc, v["b2"], 1, B)
        place(botc, v["lf"], 1, B, nt)
        e = m.NewIntVar(0, 10 * J, ""); m.Add(e == v["u1"] + v["b2"])
        f = m.NewIntVar(0, 10 * J, ""); m.Add(f == v["uh"] + v["b2"])
        g = m.NewIntVar(0, 10 * J, ""); m.Add(g == v["uh"] + v["lf"])
        place(coc, v["u1"], 0, K - 1)
        place(coc, e, 0, K - 1)
        place(coc, f, 0, K - 1)
        place(coc, g, 0, K - 1, nt)
        a = m.NewIntVar(-3 * J, 3 * J, ""); m.Add(a == v["uh"] - v["lf"])
        ab = m.NewIntVar(0, 3 * J, ""); m.AddAbsEquality(ab, a)
        place(smc, ab, 1, s, v["top"])
        sl = m.NewIntVar(0, 10 * J, ""); m.Add(sl == v["uh"] + v["d"])
        place(slc, sl, T, T + J - 1)
        m.Add(v["uh"] > v["u1"])
        m.Add(v["lf"] > v["b2"]).OnlyEnforceIf(nt)
    for cells, n in ((topc, T), (botc, B), (coc, K), (smc, s), (slc, J)):
        for c in range(n):
            m.AddExactlyOne(cells[c])
    m.AddAllDifferent([v["d"] for v in st])
    return m, st


def solve(J, s, t=60, **kw):
    m, st = build(J, s, **kw)
    so = cp_model.CpSolver(); so.parameters.max_time_in_seconds = t; so.parameters.num_workers = 4
    r = so.Solve(m)
    if r in (2, 4):
        return so.StatusName(r), [(so.Value(v["u1"]), so.Value(v["b2"]), so.Value(v["uh"]),
                                   bool(so.Value(v["top"])), so.Value(v["lf"]), so.Value(v["d"])) for v in st]
    return so.StatusName(r), None


if __name__ == "__main__":
    t = float(sys.argv[1]); b2d = sys.argv[2] == "1"
    for a in sys.argv[3:]:
        J, s = map(int, a.split(","))
        print(J, s, *solve(J, s, t, b2d=b2d), flush=True)
