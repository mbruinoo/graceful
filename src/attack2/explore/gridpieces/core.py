"""Core puzzle P(k, rho): find integers g_0>g_1>...>g_{k-1} and a permutation t of 0..k-1
with  { 2 g_r + r - rho }  =  { rho + k - t_r - g_r }  as sets.
Meaning: M = 3q+rho, holes c_r = 2q+g_r, legs 0 -> M+k-t_r -> c_r, long leg spirals over
[0..M] minus the holes (see REPORT)."""
from ortools.sat.python import cp_model
import sys
def solve(k, rho, W=None, allsol=False, extra=None):
    W = W or 4*k+4
    md = cp_model.CpModel()
    g = [md.NewIntVar(-W, W, f"g{r}") for r in range(k)]
    t = [md.NewIntVar(0, k-1, f"t{r}") for r in range(k)]
    md.AddAllDifferent(t)
    for r in range(k-1): md.Add(g[r] >= g[r+1] + 1)
    x = [[md.NewBoolVar(f"x{r}_{s}") for s in range(k)] for r in range(k)]
    for r in range(k):
        md.AddExactlyOne(x[r]); md.AddExactlyOne([x[s][r] for s in range(k)])
        for s in range(k):
            md.Add(2*g[r] + r - rho == rho + k - t[s] - g[s]).OnlyEnforceIf(x[r][s])
    if extra: extra(md, g, t)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 60
    st = sol.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [sol.Value(v) for v in g], [sol.Value(v) for v in t]
    return None if st == cp_model.INFEASIBLE else "UNKNOWN"
if __name__ == "__main__":
    for k in range(1, int(sys.argv[1])+1):
        print(k, [solve(k, rho) for rho in range(3)])
