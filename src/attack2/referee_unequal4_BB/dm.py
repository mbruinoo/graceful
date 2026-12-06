from ortools.sat.python import cp_model
from collections import Counter
def is_dm(vals):
    """exact: is the multiset vals the displacement multiset of a permutation of [1,N]?"""
    N = len(vals)
    if N == 0: return True
    if sum(vals) != 0: return False
    if max(vals) > N - 1 or min(vals) < -(N - 1): return False
    c = Counter(vals)
    # quick necessary: counts
    mdl = cp_model.CpModel()
    b = {}
    for x in range(1, N + 1):
        for v in c:
            y = x + v
            if 1 <= y <= N: b[x, v] = mdl.NewBoolVar("")
    for x in range(1, N + 1):
        mdl.AddExactlyOne([b[x, v] for v in c if (x, v) in b])
    for y in range(1, N + 1):
        mdl.AddExactlyOne([b[y - v, v] for v in c if (y - v, v) in b])
    for v, n in c.items():
        mdl.Add(sum(b[x, v] for x in range(1, N + 1) if (x, v) in b) == n)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1
    r = s.Solve(mdl)
    return r == cp_model.OPTIMAL or r == cp_model.FEASIBLE
