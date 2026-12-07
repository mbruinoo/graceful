from ortools.sat.python import cp_model
import sys
def solve(k, G, S, hint=None):
    md=cp_model.CpModel()
    t={g:md.NewIntVar(0,k-1,f"t{g}") for g in G}
    md.AddAllDifferent(list(t.values()))
    md.AddAllDifferent([g+t[g] for g in G])
    for g in G: md.AddAllowedAssignments([t[g]],[(s-g,) for s in S if 0<=s-g<k])
    sol=cp_model.CpSolver(); sol.parameters.max_time_in_seconds=20
    st=sol.Solve(md)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE): return {g:sol.Value(t[g]) for g in G}
    return None
for k in range(2,22,2):
    G=[g for g in range(-(k-2)//2,(k+2)//2+1) if g!=1]
    S=[s for s in range(0,k+2) if s not in (k//2,k//2+1)]
    r=solve(k,G,S)
    print(k, r and [ (g,r[g],g+r[g]) for g in sorted(G)])
