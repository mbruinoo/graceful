# sat.py SEC WORKERS < codes : CP-SAT (ortools) search for a labelling with v on 0 in which y comes off alone; second finder, output as find.cpp.  Answer NO = solver's INFEASIBLE, not a checked proof.
import sys
from ortools.sat.python import cp_model
from lib import *
for s in sys.stdin.read().split():
    par,tag=flat(s); n=len(par); N=n-1; y=tag.index('['); m=cp_model.CpModel(); x=[m.NewIntVar(0,N,'') for _ in range(n)]; m.Add(x[0]==0); m.AddAllDifferent(x); D=[None]; U=[None]
    kid=[[] for _ in par]
    for i in range(1,n): kid[par[i]].append(i)
    for i in range(1,n):
        d=m.NewIntVar(1,N,''); b=m.NewBoolVar(''); m.Add(d==x[i]-x[par[i]]).OnlyEnforceIf(b); m.Add(d==x[par[i]]-x[i]).OnlyEnforceIf(b.Not()); D.append(d); U.append(b)
    m.AddAllDifferent(D[1:])
    for i in range(1,n):
        if i==y: continue
        c=m.NewBoolVar(''); m.Add(D[i]>D[y]).OnlyEnforceIf(c); m.Add(D[i]<D[y]).OnlyEnforceIf(c.Not())
        lo,hi=m.NewBoolVar(''),m.NewBoolVar(''); m.Add(x[i]<x[y]).OnlyEnforceIf(lo); m.Add(x[i]>x[y]).OnlyEnforceIf(lo.Not())
        if par[i]==par[y]: hi=None
        P=par[i]
        if P==0: pl=1
        elif P==par[y]: pl=U[y]
        else: pl=m.NewBoolVar(''); m.Add(x[P]<x[y]).OnlyEnforceIf(pl); m.Add(x[P]>x[y]).OnlyEnforceIf(pl.Not())
        # c true iff lo != pl
        if isinstance(pl,int): m.Add(lo==0).OnlyEnforceIf(c); m.Add(lo==1).OnlyEnforceIf(c.Not())
        else: m.Add(lo+pl==1).OnlyEnforceIf(c); m.Add(lo==pl).OnlyEnforceIf(c.Not())
    for k in kid:
        L=[c for c in k if not kid[c] and c!=y]
        for a,b in zip(L,L[1:]): m.Add(x[a]<x[b])
    r=cp_model.CpSolver(); r.parameters.max_time_in_seconds=float(sys.argv[1]); r.parameters.num_workers=int(sys.argv[2]); q=r.Solve(m)
    if q in(cp_model.OPTIMAL,cp_model.FEASIBLE): print(s,'YES',','.join(str(r.Value(z)) for z in x),flush=True)
    else: print(s,'NO' if q==cp_model.INFEASIBLE else '?',flush=True)
