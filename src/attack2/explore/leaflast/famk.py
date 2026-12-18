# Throw "last leaf of length <= 3" at structured families: smallest K for which a labelling with 0 on v has a leaf of
# length <= K passing Lemma IC (first layer only).  usage: famk.py timelimit
import sys,time
from ortools.sat.python import cp_model
TL=float(sys.argv[1]) if len(sys.argv)>1 else 60
def solve(E,v,K):
    n=len(E)+1; adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    m=cp_model.CpModel(); x=[m.NewIntVar(0,n-1,'') for i in range(n)]
    m.AddAllDifferent(x); m.Add(x[v]==0); d=[];lo=[];hi=[]
    for a,b in E:
        de=m.NewIntVar(1,n-1,''); l=m.NewIntVar(0,n-1,''); h=m.NewIntVar(0,n-1,'')
        m.AddMinEquality(l,[x[a],x[b]]); m.AddMaxEquality(h,[x[a],x[b]]); m.Add(de==h-l); d.append(de);lo.append(l);hi.append(h)
    m.AddAllDifferent(d); p=m.NewIntVar(1,n-1,''); kk=m.NewIntVar(1,K,''); S=[]
    for i,(a,b) in enumerate(E):
        for u in (a,b):
            if len(adj[u])==1 and u!=v and v not in adj[u]:
                s=m.NewBoolVar(''); S.append(s); m.Add(p==x[u]).OnlyEnforceIf(s); m.Add(kk==d[i]).OnlyEnforceIf(s)
    m.AddExactlyOne(S)
    for i in range(len(E)):
        b1=m.NewBoolVar('');b2=m.NewBoolVar('');c=m.NewBoolVar('')
        m.Add(lo[i]<p).OnlyEnforceIf(b1); m.Add(lo[i]>=p).OnlyEnforceIf(b1.Not())
        m.Add(p<hi[i]).OnlyEnforceIf(b2); m.Add(p>=hi[i]).OnlyEnforceIf(b2.Not())
        m.AddBoolAnd([b1,b2]).OnlyEnforceIf(c); m.AddBoolOr([b1.Not(),b2.Not()]).OnlyEnforceIf(c.Not())
        m.Add(d[i]>kk).OnlyEnforceIf(c); m.Add(d[i]<=kk).OnlyEnforceIf(c.Not())
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=4
    r=s.Solve(m)
    return 'yes' if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else ('no' if r==cp_model.INFEASIBLE else '?')
def spider(legs):
    E=[];c=1
    for L in legs:
        prev=0
        for _ in range(L): E.append((prev,c)); prev=c; c+=1
    return E
def binary(h):
    n=2**(h+1)-1; return [((i-1)//2,i) for i in range(1,n)]
def doublebroom(j,L):   # centre with j branches, each a path of L-1 edges ending in 2 leaves
    E=[];c=1
    for _ in range(j):
        prev=0
        for _ in range(L-1): E.append((prev,c)); prev=c; c+=1
        E+= [(prev,c),(prev,c+1)]; c+=2
    return E
FAM=[('spider, %d legs of 2'%j,spider([2]*j)) for j in (3,4,5,6,8,10,12,15,20)]+[('spider, %d legs of 3'%j,spider([3]*j)) for j in (3,4,6,8,12)]+\
    [('spider, %d legs of 5'%j,spider([5]*j)) for j in (3,5,8)]+[('binary tree, height %d'%h,binary(h)) for h in (2,3,4,5)]+[('%d forked branches'%j,doublebroom(j,2)) for j in (3,4,6,8,12)]
for name,E in FAM:
    res=[]; t0=time.time()
    for K in (1,2,3,4,6):
        r=solve(E,0,K); res.append('K=%d:%s'%(K,r))
        if r=='yes': break
    print('%-26s n=%-3d %s  (%.0fs)'%(name,len(E)+1,' '.join(res),time.time()-t0),flush=True)
