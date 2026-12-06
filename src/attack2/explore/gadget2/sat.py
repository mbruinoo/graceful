# CP-SAT decider for jump multisets.  find(X) -> rho list (rho[0] = image of 1) or None
from collections import Counter
from ortools.sat.python import cp_model

def find(X, extra=None, time=60, workers=4):
    D = len(X); c = Counter(X)
    if sum(X) != 0: return None
    m = cp_model.CpModel()
    v = {}
    for i in range(1, D + 1):
        for d in c:
            j = i + d
            if 1 <= j <= D: v[i, j] = m.NewBoolVar("")
    for i in range(1, D + 1):
        m.AddExactlyOne([v[i, j] for j in range(1, D + 1) if (i, j) in v])
        m.AddExactlyOne([v[j, i] for j in range(1, D + 1) if (j, i) in v])
    for d in c:
        m.Add(sum(v[i, i + d] for i in range(1, D + 1) if (i, i + d) in v) == c[d])
    if extra: extra(m, v, D)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = workers
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        rho = [0] * D
        for (i, j), b in v.items():
            if s.Value(b): rho[i - 1] = j
        assert sorted(rho) == list(range(1, D + 1)) and sorted(rho[i] - i - 1 for i in range(D)) == sorted(X)
        return rho
    if r == cp_model.INFEASIBLE: return None
    return "timeout"

def jumps(rho): return sorted(r - i - 1 for i, r in enumerate(rho))
