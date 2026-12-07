"""Definition checker and a CP-SAT model for top blocks of k legs of length 2.
A leg is (u, v): inner u, outer v, d = |v-u|."""
from ortools.sat.python import cp_model

def check(m, k, legs):
    """True iff legs form a top block at offset m with k legs (from the definition)."""
    if len(legs) != k: return False
    labs = sorted([u for u, v in legs] + [v for u, v in legs])
    if labs != list(range(m+1, m+2*k+1)): return False
    O = sorted(v for u, v in legs)
    D = sorted(abs(v-u) for u, v in legs)
    if O != D: return False
    return all(0 < abs(v-u) < u for u, v in legs)

def model(m, k):
    N = m + 2*k; L = range(m+1, N+1)
    M = cp_model.CpModel()
    e = {}
    for v in L:
        for d in L:
            for s in (1, -1):
                u = v + s*d
                if u in L and u != v and u != d and d < u:
                    e[v, d, s] = M.NewBoolVar('')
    o = {x: M.NewBoolVar('') for x in L}
    byv = {x: [] for x in L}; byd = {x: [] for x in L}; byu = {x: [] for x in L}
    for (v, d, s), var in e.items():
        byv[v].append(var); byd[d].append(var); byu[v+s*d].append(var)
    for x in L:
        M.Add(sum(byv[x]) == o[x]); M.Add(sum(byd[x]) == o[x]); M.Add(sum(byu[x]) == 1 - o[x])
    return M, e, o

def solve(M, e, t=60, workers=2, seed=0):
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = t
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted((v+s*d, v) for (v, d, s), var in e.items() if S.Value(var)), r == cp_model.OPTIMAL
    return None, r == cp_model.INFEASIBLE

def runs(S):
    S = sorted(S); out = []
    if not S: return out
    a = b = S[0]
    for x in S[1:]:
        if x == b+1: b = x
        else: out.append((a, b)); a = b = x
    out.append((a, b)); return out
