import sys
from ortools.sat.python import cp_model
legs=list(map(int,sys.argv[1:])); m=sum(legs)
M=cp_model.CpModel(); lab=[]; ds=[]
for L in legs:
    prev=None; pd=None
    for i in range(L):
        x=M.NewIntVar(1,m,''); lab.append(x)
        d=M.NewIntVar(1,m,''); ds.append(d)
        if prev is None: M.Add(d==x)
        else:
            t=M.NewIntVar(-m,m,''); M.Add(t==x-prev); M.AddAbsEquality(d,t); M.Add(d<pd)
        prev,pd=x,d
M.AddAllDifferent(lab); M.AddAllDifferent(ds)
s=cp_model.CpSolver(); s.parameters.num_workers=4; s.parameters.max_time_in_seconds=1200
r=s.Solve(M); print(legs,s.StatusName(r))
if r in(cp_model.OPTIMAL,cp_model.FEASIBLE):
    out=[];k=0
    for L in legs: out.append([s.Value(lab[k+i]) for i in range(L)]);k+=L
    print(out)
