# Full three-step certificate for 3-leg spiders, centre v at 0:
#   last step  = a whole leg inserted at 0 (remainder graceful after closing up),
#   before it  = another whole leg inserted at 0,
#   what is left = one leg plus the centre, labelled as the zigzag path 0, L, 1, L-1, ... from the centre,
#   which is built by peel steps alone.  A solution proves (T, centre) is in the class G of (153).  CP-SAT, all 6 leg orders.
import sys,time
from itertools import permutations
from ortools.sat.python import cp_model
TL=float(sys.argv[1]) if len(sys.argv)>1 else 120
def spider(legs):
    E=[];c=1;L=[]
    for k in legs:
        prev=0; leg=[]
        for _ in range(k): E.append((prev,c)); leg.append(c); prev=c; c+=1
        L.append(leg)
    return E,L
def compress(m,x,keep,drop):
    c={}
    for u in keep:
        bs=[]
        for s in drop:
            b=m.NewBoolVar(''); m.Add(x[s]<x[u]).OnlyEnforceIf(b); m.Add(x[s]>x[u]).OnlyEnforceIf(b.Not()); bs.append(b)
        c[u]=m.NewIntVar(0,len(keep)-1,''); m.Add(c[u]==x[u]-sum(bs))
    return c
def grace(m,E,x,keep):
    d=[]
    for a,b in E:
        if a in keep and b in keep:
            de=m.NewIntVar(1,len(keep)-1,''); m.AddAbsEquality(de,x[a]-x[b]); d.append(de)
    m.AddAllDifferent(d)
def solve(legs,order):
    E,L=spider(legs); n=len(E)+1; V=set(range(n))
    m=cp_model.CpModel(); x={u:m.NewIntVar(0,n-1,'') for u in V}; m.AddAllDifferent(list(x.values())); m.Add(x[0]==0); grace(m,E,x,V)
    last,mid,first=order
    K1=V-set(L[last]); c1=compress(m,x,K1,L[last]); grace(m,E,c1,K1)
    K2=K1-set(L[mid]); c2=compress(m,c1,K2,L[mid])
    k=len(L[first]); zig=[0]+[ (k-i//2) if i%2==0 else (i+1)//2 for i in range(k)]
    for i,u in enumerate([0]+L[first]): m.Add(c2[u]==zig[i])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=4; r=s.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        f={u:s.Value(x[u]) for u in V}; assert sorted(abs(f[a]-f[b]) for a,b in E)==list(range(1,n))
        return 'yes',[f[u] for u in range(n)]
    return ('no' if r==cp_model.INFEASIBLE else '?'),None
for legs in [(14,6,1),(15,5,1),(16,6,1),(17,7,1),(20,5,3),(20,6,3),(21,4,4),(21,7,1)]:
    t=time.time(); out=[]
    for order in permutations(range(3)):
        r,f=solve(legs,order); out.append('%s<-%s<-%s:%s'%(legs[order[2]],legs[order[1]],legs[order[0]],r))
        if r=='yes': break
    print('S%s n=%d: %s (%.0fs)'%(legs,sum(legs)+1,' '.join(out),time.time()-t),flush=True)
    if r=='yes': print('    labels (centre, then legs in order):',f)
