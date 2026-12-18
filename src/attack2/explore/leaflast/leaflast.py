# usage: leaflast.py n count seed [K] [timelimit]
import sys,random,time
from ortools.sat.python import cp_model
n,cnt,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); K=int(sys.argv[4]) if len(sys.argv)>4 else 0; TL=float(sys.argv[5]) if len(sys.argv)>5 else 120
rng=random.Random(seed)
def rtree(n):
    while True:
        pr=[rng.randrange(n) for _ in range(n-2)]; deg=[1]*n
        for x in pr: deg[x]+=1
        E=[]; import heapq; lv=[i for i in range(n) if deg[i]==1]; heapq.heapify(lv)
        for x in pr:
            l=heapq.heappop(lv); E.append((l,x)); deg[x]-=1
            if deg[x]==1: heapq.heappush(lv,x)
        E.append((heapq.heappop(lv),heapq.heappop(lv)))
        adj=[[] for _ in range(n)]
        for a,b in E: adj[a].append(b); adj[b].append(a)
        deep=[v for v in range(n) if len(adj[v])>=3 and all(len(adj[c])>1 for c in adj[v])]
        if deep: return E,adj,rng.choice(deep)
def solve(E,adj,v):
    m=cp_model.CpModel(); x=[m.NewIntVar(0,n-1,'x%d'%i) for i in range(n)]
    m.AddAllDifferent(x); m.Add(x[v]==0)
    d=[];lo=[];hi=[]
    for a,b in E:
        de=m.NewIntVar(1,n-1,''); l=m.NewIntVar(0,n-1,''); h=m.NewIntVar(0,n-1,'')
        m.AddMinEquality(l,[x[a],x[b]]); m.AddMaxEquality(h,[x[a],x[b]]); m.Add(de==h-l)
        d.append(de);lo.append(l);hi.append(h)
    m.AddAllDifferent(d)
    p=m.NewIntVar(1,n-1,'p'); kk=m.NewIntVar(1,K if K else n-1,'k'); S=[]
    for i,(a,b) in enumerate(E):
        for u in (a,b):
            if len(adj[u])==1 and u!=v:
                s=m.NewBoolVar(''); S.append(s); m.Add(p==x[u]).OnlyEnforceIf(s); m.Add(kk==d[i]).OnlyEnforceIf(s)
    m.AddExactlyOne(S)
    for i in range(len(E)):
        b1=m.NewBoolVar('');b2=m.NewBoolVar('');c=m.NewBoolVar('')
        m.Add(lo[i]<p).OnlyEnforceIf(b1); m.Add(lo[i]>=p).OnlyEnforceIf(b1.Not())
        m.Add(p<hi[i]).OnlyEnforceIf(b2); m.Add(p>=hi[i]).OnlyEnforceIf(b2.Not())
        m.AddBoolAnd([b1,b2]).OnlyEnforceIf(c); m.AddBoolOr([b1.Not(),b2.Not()]).OnlyEnforceIf(c.Not())
        m.Add(d[i]>kk).OnlyEnforceIf(c); m.Add(d[i]<=kk).OnlyEnforceIf(c.Not())
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=4; s.parameters.random_seed=seed
    r=s.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        f=[s.Value(t) for t in x]; assert sorted(abs(f[a]-f[b]) for a,b in E)==list(range(1,n)) and f[v]==0
        return 'found',s.Value(kk),f
    return ('none' if r==cp_model.INFEASIBLE else 'timeout'),None,None
for t in range(cnt):
    E,adj,v=rtree(n); t0=time.time(); st,k,f=solve(E,adj,v)
    print('n=%d K=%s tree#%d deg(v)=%d leaves=%d -> %s k=%s  %.1fs'%(n,K or '-',t,len(adj[v]),sum(len(a)==1 for a in adj),st,k,time.time()-t0),flush=True)
    if st=='none': print('   INFEASIBLE tree',E,'v',v,flush=True)
