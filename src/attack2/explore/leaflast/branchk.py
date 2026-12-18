# "A whole branch last" at scale (first layer): graceful labelling with 0 on v such that deleting one component of T - v
# and closing the gaps leaves a graceful labelling.  CP-SAT.  usage: branchk.py timelimit
import sys,time,random
from ortools.sat.python import cp_model
TL=float(sys.argv[1]) if len(sys.argv)>1 else 60
def branches(E,v):
    n=len(E)+1; adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    out=[]
    for w in adj[v]:
        S={w}; st=[w]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y!=v and y not in S: S.add(y); st.append(y)
        out.append(S)
    return out
def solve(E,v,S):
    n=len(E)+1; R=[u for u in range(n) if u not in S]
    m=cp_model.CpModel(); x=[m.NewIntVar(0,n-1,'') for i in range(n)]
    m.AddAllDifferent(x); m.Add(x[v]==0); d=[]
    for a,b in E:
        de=m.NewIntVar(1,n-1,''); m.AddAbsEquality(de,x[a]-x[b]); d.append(de)
    m.AddAllDifferent(d)
    c={}
    for u in R:
        bs=[]
        for s in S:
            b=m.NewBoolVar(''); m.Add(x[s]<x[u]).OnlyEnforceIf(b); m.Add(x[s]>x[u]).OnlyEnforceIf(b.Not()); bs.append(b)
        c[u]=m.NewIntVar(0,len(R)-1,''); m.Add(c[u]==x[u]-sum(bs))
    d2=[]
    for a,b in E:
        if a in S or b in S: continue
        de=m.NewIntVar(1,len(R)-1,''); m.AddAbsEquality(de,c[a]-c[b]); d2.append(de)
    m.AddAllDifferent(d2)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=4
    r=s.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        f=[s.Value(t) for t in x]; assert sorted(abs(f[a]-f[b]) for a,b in E)==list(range(1,n))
        g={u:f[u]-sum(f[t]<f[u] for t in S) for u in R}; assert sorted(abs(g[a]-g[b]) for a,b in E if a in g and b in g)==list(range(1,len(R))) and g[v]==0
        return 'yes'
    return 'no' if r==cp_model.INFEASIBLE else '?'
def spider(legs):
    E=[];c=1
    for L in legs:
        prev=0
        for _ in range(L): E.append((prev,c)); prev=c; c+=1
    return E
def starlegs(a,legs):   # centre 0; one neighbour carrying a leaves; plus legs
    E=[(0,1)]+[(1,2+i) for i in range(a)]; c=2+a
    for L in legs:
        prev=0
        for _ in range(L): E.append((prev,c)); prev=c; c+=1
    return E
def forked(j):
    E=[];c=1
    for _ in range(j): E+=[(0,c),(c,c+1),(c,c+2)]; c+=3
    return E
def rtree(n,rng):
    while True:
        pr=[rng.randrange(n) for _ in range(n-2)]; deg=[1]*n
        for q in pr: deg[q]+=1
        import heapq; E=[]; lv=[i for i in range(n) if deg[i]==1]; heapq.heapify(lv)
        for q in pr:
            l=heapq.heappop(lv); E.append((l,q)); deg[q]-=1
            if deg[q]==1: heapq.heappush(lv,q)
        E.append((heapq.heappop(lv),heapq.heappop(lv)))
        adj=[[] for _ in range(n)]
        for a,b in E: adj[a].append(b); adj[b].append(a)
        deep=[v for v in range(n) if len(adj[v])>=2 and all(len(adj[c])>1 for c in adj[v])]
        if deep: return E,rng.choice(deep)
FAM=[('star with %d leaves + two 2-legs'%a,starlegs(a,[2,2]),0) for a in (2,3,4,5,6,8,10)]+\
    [('spider, %d legs of 2'%j,spider([2]*j),0) for j in (3,6,10,15,20,30)]+[('spider, %d legs of 3'%j,spider([3]*j),0) for j in (4,8,12)]+\
    [('%d forked branches'%j,forked(j),0) for j in (3,6,8,12)]
rng=random.Random(5)
for n in (20,30,50):
    for t in range(5): E,v=rtree(n,rng); FAM.append(('random tree %d#%d'%(n,t),E,v))
for name,E,v in FAM:
    t0=time.time(); res=[]; seen=set()
    for S in sorted(branches(E,v),key=len):
        if len(S)==len(E): continue
        key=len(S)
        if name.startswith(('spider','star','%d forked'%0)) or 'forked' in name:
            if key in seen: continue
            seen.add(key)
        r=solve(E,v,S); res.append('branch of %d:%s'%(len(S),r))
        if r=='yes': break
    print('%-34s n=%-3d deg(v)=%-2d %s  (%.0fs)'%(name,len(E)+1,len(branches(E,v)),' '.join(res),time.time()-t0),flush=True)
