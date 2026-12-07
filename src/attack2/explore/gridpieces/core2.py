from ortools.sat.python import cp_model
import sys
def solve(k, rho, W=None):
    W = W or 4*k+4
    md = cp_model.CpModel()
    g = [md.NewIntVar(-W, W, f"g{r}") for r in range(k)]
    t = [md.NewIntVar(0, k-1, f"t{r}") for r in range(k)]
    md.AddAllDifferent(t)
    for r in range(k-1): md.Add(g[r] >= g[r+1] + 1)
    x = [[md.NewBoolVar("") for s in range(k)] for r in range(k)]
    for r in range(k):
        md.AddExactlyOne(x[r]); md.AddExactlyOne([x[s][r] for s in range(k)])
        for s in range(k):
            md.Add(2*g[r] + r - rho == rho + k - t[s] - g[s]).OnlyEnforceIf(x[r][s])
    md.Minimize(g[0]-g[k-1])
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 30; sol.parameters.num_workers=4
    st = sol.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        G=[sol.Value(v) for v in g]; T=[sol.Value(v) for v in t]
        sig=[[s for s in range(k) if sol.Value(x[r][s])][0] for r in range(k)]
        return st==cp_model.OPTIMAL, G, T, sig
    return None
for k in range(int(sys.argv[1]), int(sys.argv[2])+1):
    for rho in range(3):
        if k%3 and rho!=1: continue
        r=solve(k,rho)
        if r:
            opt,G,T,sig=r
            print(k,rho,'opt' if opt else 'feas','spread',G[0]-G[-1],'g',G,'t',T,'sigma',sig)
