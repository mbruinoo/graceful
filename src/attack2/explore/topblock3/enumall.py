"""Enumerate all top blocks (m, k) with CP-SAT; print outer sets and counts."""
import sys
from ortools.sat.python import cp_model
from collections import Counter
def enum(m, k, limit=10**6):
    lo, hi = m+1, m+2*k
    M = cp_model.CpModel(); E = {}
    for v in range(lo, hi+1):
        for x in range(lo, hi+1):
            for sg in '+-':
                u = v + x if sg == '+' else v - x
                if not (lo <= u <= hi) or u in (v, x): continue
                if sg == '-' and not 2*x < v: continue
                E[v, x, sg] = M.NewBoolVar("")
    outer = {z: M.NewBoolVar("") for z in range(lo, hi+1)}
    A = {z: [] for z in outer}; T = {z: [] for z in outer}; I = {z: [] for z in outer}
    for (v, x, sg), var in E.items():
        A[v].append(var); T[x].append(var); I[v + x if sg == '+' else v - x].append(var)
    for z in outer:
        M.Add(sum(A[z]) == outer[z]); M.Add(sum(T[z]) == outer[z]); M.Add(sum(I[z]) == 1 - outer[z])
    sols = []
    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            sols.append(sorted(key for key, var in E.items() if self.Value(var)))
            if len(sols) >= limit: self.StopSearch()
    S = cp_model.CpSolver(); S.parameters.enumerate_all_solutions = True
    S.Solve(M, CB())
    return sols
if __name__ == "__main__":
    m, k = int(sys.argv[1]), int(sys.argv[2])
    sols = enum(m, k)
    print("m", m, "k", k, "solutions", len(sols))
    C = Counter(tuple(v for v, x, s in L) for L in sols)
    for O, c in sorted(C.items())[:40]: print(c, O)
