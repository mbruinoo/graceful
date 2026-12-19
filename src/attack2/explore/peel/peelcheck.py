# Independent check of a kill: direct model (no bracket rule). Graceful line of T', and after deleting the leaf and
# closing the gap the line of T'-leaf is graceful.  Lists which leaf bracket lengths d are possible.
#   python3 peelcheck.py a b L
import sys
from ortools.sat.python import cp_model
a,b,L=map(int,sys.argv[1:4]); E=[(0,1),(0,2)]; k=3
for h,c in ((1,a),(2,b)):
    for _ in range(c): E.append((h,k)); k+=1
v=0
for _ in range(L): E.append((v,k)); v=k; k+=1
leaf=k; E.append((v,leaf)); n=k+1; ok=[]
for d in range(1,n):
    M=cp_model.CpModel(); p=[M.NewIntVar(0,n-1,'') for _ in range(n)]; M.AddAllDifferent(p); q=[]; Ls=[]; Qs=[]
    for u in range(n):
        ab=M.NewBoolVar(''); M.Add(p[u]>p[leaf]).OnlyEnforceIf(ab); M.Add(p[u]<=p[leaf]).OnlyEnforceIf(ab.Not())
        x=M.NewIntVar(0,n-1,''); M.Add(x==p[u]-ab); q.append(x)
    for (s,t) in E:
        l=M.NewIntVar(1,n-1,''); df=M.NewIntVar(-n,n,''); M.Add(df==p[s]-p[t]); M.AddAbsEquality(l,df); Ls.append(l)
        if leaf in (s,t): M.Add(l==d); continue
        l2=M.NewIntVar(1,n-2,''); d2=M.NewIntVar(-n,n,''); M.Add(d2==q[s]-q[t]); M.AddAbsEquality(l2,d2); Qs.append(l2)
    M.AddAllDifferent(Ls); M.AddAllDifferent(Qs)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=60; s.parameters.num_workers=4; r=s.Solve(M)
    ok.append((d,'yes' if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else 'no' if r==cp_model.INFEASIBLE else '?'))
print('D(%d,%d) L=%d n=%d: leaf bracket lengths that peel:'%(a,b,L,n),[d for d,r in ok if r=='yes'],'undecided',[d for d,r in ok if r=='?'])
