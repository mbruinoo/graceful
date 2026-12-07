"""Tops Lemma certificates: for each k and rho (M=L+k=3q+rho) solve the core puzzle
{g + t(g)} = {2rho + k - 2g - r(g)} by CP-SAT, then verify the resulting deals of (L,2^k)
from the definition for every L in the class up to LMAX."""
import sys, json
from ortools.sat.python import cp_model
from topsrule import build
from check import check_deal
def core(k,rho,W=None):
    W=W or 2*k+4
    md=cp_model.CpModel()
    g=[md.NewIntVar(-W,W,"") for r in range(k)]
    t=[md.NewIntVar(0,k-1,"") for r in range(k)]
    md.AddAllDifferent(t)
    for r in range(k-1): md.Add(g[r]>=g[r+1]+1)
    x=[[md.NewBoolVar("") for s in range(k)] for r in range(k)]
    for r in range(k):
        md.AddExactlyOne(x[r]); md.AddExactlyOne([x[s][r] for s in range(k)])
        for s in range(k): md.Add(2*g[r]+r-rho==rho+k-t[s]-g[s]).OnlyEnforceIf(x[r][s])
    sol=cp_model.CpSolver(); sol.parameters.max_time_in_seconds=120; sol.parameters.num_workers=4
    st=sol.Solve(md)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE): return [sol.Value(v) for v in g],[sol.Value(v) for v in t]
    return "INFEASIBLE" if st==cp_model.INFEASIBLE else "UNKNOWN"
if __name__=="__main__":
    K=int(sys.argv[1]); LMAX=int(sys.argv[2]); out={}
    for k in range(1,K+1):
        for rho in range(3):
            if k%3 and rho!=1: continue      # sum obstruction: 3 | k(2rho+1)
            c=core(k,rho)
            if isinstance(c,str): print(k,rho,c); continue
            G,T=c; bad=[]
            for L in range(1,LMAX+1):
                if (L+k)%3!=rho: continue
                d=build(L,k,G,T)
                if not(d and check_deal(d,[L]+[2]*k)[0]): bad.append(L)
            L0=max(bad)+3 if bad else 1
            ok_after = all(b < L0 for b in bad)
            print(f"k={k} rho={rho} G={G} T={T}  valid for every L>={L0} in class (checked to {LMAX}); failures below: {bad[-3:]}")
            out[f"{k},{rho}"]=(G,T,L0)
    json.dump(out,open("certs.json","w"))
