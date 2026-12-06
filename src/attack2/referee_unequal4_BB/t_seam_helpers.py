from ortools.sat.python import cp_model
def find_perm(vals):
    """sigma, pi lists (index aligned with vals) bijections of [1,N] with pi-sigma=vals, or None"""
    N = len(vals)
    mdl = cp_model.CpModel()
    sg = [mdl.NewIntVar(1, N, "") for _ in range(N)]
    pi = [mdl.NewIntVar(1, N, "") for _ in range(N)]
    mdl.AddAllDifferent(sg); mdl.AddAllDifferent(pi)
    for i, v in enumerate(vals): mdl.Add(pi[i] - sg[i] == v)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1
    r = s.Solve(mdl)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE): return [s.Value(x) for x in sg], [s.Value(x) for x in pi]
    return None

