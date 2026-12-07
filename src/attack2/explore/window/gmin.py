"""Fewest interval gadgets tiling [m+1,m+2k] (exploration)."""
import sys
from ortools.sat.python import cp_model
from gadgets import cands

def gmin(m, k, t=60, maxg=None):
    N = m + 2*k
    C = cands(m, k)
    M = cp_model.CpModel()
    x = [M.NewBoolVar('') for _ in C]
    cov = {l: [] for l in range(m+1, N+1)}
    for i, (g, S) in enumerate(C):
        for l in S: cov[l].append(x[i])
    for l in cov: M.AddExactlyOne(cov[l])
    M.Minimize(sum(x))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = t; S.parameters.num_workers = 2
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted([C[i][0] for i in range(len(C)) if S.Value(x[i])], key=lambda g: -g[-1]), r == cp_model.OPTIMAL
    return None

if __name__ == '__main__':
    m = int(sys.argv[1]); ks = range(int(sys.argv[2]), int(sys.argv[3])+1)
    for k in ks:
        print(m, k, k-4*m-2, gmin(m, k, float(sys.argv[4]) if len(sys.argv)>4 else 60), flush=True)
