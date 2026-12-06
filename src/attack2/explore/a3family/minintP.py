# minintP.py -- problem Q: minimise the number of maximal intervals of the left-end set P (optionally also of H).
import sys
from ortools.sat.python import cp_model


def run(J, t, alsoH=False):
    m = cp_model.CpModel(); D = range(1, J + 1); N = 3 * J
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    h = {d: m.NewIntVar(2 * J - d, 3 * J - 1 - d, "") for d in D}
    f = {d: m.NewIntVar(0, 3 * J - 1, "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    m.AddAllDifferent([h[d] + d for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < h[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - h[d]); lam.append(x)
    m.AddAllDifferent(lam)
    # cell roles
    role = {}
    for c in range(N):
        role[c] = {}
    def onehot(var, nm):
        for c in range(N):
            b = m.NewBoolVar(""); m.Add(var == c).OnlyEnforceIf(b); m.Add(var != c).OnlyEnforceIf(b.Not())
            role[c].setdefault(nm, []).append(b)
    for d in D:
        onehot(p[d], "P"); onehot(h[d], "H"); onehot(f[d], "F")
    inP, inH = [], []
    for c in range(N):
        m.AddExactlyOne(role[c]["P"] + role[c]["H"] + role[c]["F"])
        a = m.NewBoolVar(""); m.Add(sum(role[c]["P"]) == 1).OnlyEnforceIf(a); m.Add(sum(role[c]["P"]) == 0).OnlyEnforceIf(a.Not()); inP.append(a)
        b = m.NewBoolVar(""); m.Add(sum(role[c]["H"]) == 1).OnlyEnforceIf(b); m.Add(sum(role[c]["H"]) == 0).OnlyEnforceIf(b.Not()); inH.append(b)
    def starts(arr):
        st = []
        for c in range(N):
            s_ = m.NewBoolVar("")
            if c == 0:
                m.Add(s_ == arr[0])
            else:
                m.AddBoolAnd([arr[c], arr[c - 1].Not()]).OnlyEnforceIf(s_)
                m.AddBoolOr([arr[c].Not(), arr[c - 1]]).OnlyEnforceIf(s_.Not())
            st.append(s_)
        return st
    obj = sum(starts(inP))
    if alsoH:
        obj = obj + sum(starts(inH))
    m.Minimize(obj)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r not in (2, 4):
        print(J, s.StatusName(r)); return
    P = sorted(s.Value(p[d]) for d in D)
    H = sorted(s.Value(h[d]) for d in D)
    def ivs(S):
        out = []
        for x in S:
            if out and out[-1][1] == x - 1: out[-1][1] = x
            else: out.append([x, x])
        return out
    print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound(), "P", ivs(P), "H", ivs(H))
    print("   ", [(d, s.Value(p[d]), s.Value(h[d]), s.Value(f[d])) for d in D])


if __name__ == "__main__":
    aH = sys.argv[1] == "H"
    for J in map(int, sys.argv[3:]):
        run(J, float(sys.argv[2]), aH)
