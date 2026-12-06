import sys
from collections import Counter
from ortools.sat.python import cp_model
def Q2(O): return [2*s*v for b in O for v in range(1, b+1) for s in (1, -1)]
def smooth(X, time=20, sym=True, obj="lin"):
    D = len(X); c = Counter(X)
    m = cp_model.CpModel()
    r = [None] + [m.NewIntVar(1, D, "") for _ in range(D)]
    m.AddAllDifferent(r[1:])
    v = {}
    for i in range(1, D+1):
        lits = []
        for d in c:
            if 1 <= i + d <= D:
                b = m.NewBoolVar(""); v[i, d] = b; lits.append(b); m.Add(r[i] == i + d).OnlyEnforceIf(b)
        m.AddExactlyOne(lits)
    for d in c: m.Add(sum(b for (i, dd), b in v.items() if dd == d) == c[d])
    if sym:
        for i in range(1, D+1): m.Add(r[D+1-i] == D+1-r[i])
    g = []
    for i in range(1, D-1):
        b = m.NewBoolVar(""); m.Add(r[i+1]-r[i] == r[i+2]-r[i+1]).OnlyEnforceIf(b); g.append(b)
    m.Maximize(sum(g))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [s.Value(r[i]) for i in range(1, D+1)], int(s.ObjectiveValue()), s.StatusName(st)
if __name__ == "__main__":
    a = int(sys.argv[1]); B = int(sys.argv[2]); T = float(sys.argv[3])
    for b in range(a+1, B+1):
        print(a, b, smooth(Q2((a, b)), T), flush=True)
