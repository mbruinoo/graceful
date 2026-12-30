"""Part D on random trees. Expected (written before the first run): every pair the parity rule allows is found. python3 next_big.py n trees seed"""
import sys,random
from ortools.sat.python import cp_model
n,K,seed=map(int,sys.argv[1:4]); R=random.Random(seed); tried=law=no=unk=0
for t in range(K):
    E=[(R.randrange(i),i) for i in range(1,n)]; adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    trip=[(u,v,w) for u in range(n) for v in adj[u] for w in adj[u] if v!=w and len(adj[u])>1 and len(adj[v])>1]
    for u,v,w in R.sample(trip,min(6,len(trip))):
        ev=sorted({u:'u',v:'v',w:'w'}.get(x,'-') for x in range(n) if len(adj[x])%2==0)
        if (n%2==0 and ev in (['u','v'],['v','w'])) or (n%2==1 and ev in (['w'],['u','v','w'])): law+=1; continue
        m=cp_model.CpModel(); f=[m.NewIntVar(0,n-1,'') for _ in range(n)]; L=[m.NewIntVar(1,n-1,'') for _ in E]
        m.AddAllDifferent(f); m.AddAllDifferent(L)
        for (a,b),l in zip(E,L): m.AddAbsEquality(l,f[a]-f[b])
        m.Add(f[u]==0); m.Add(f[v]==n-1); m.Add(f[w]==n-2)
        s=cp_model.CpSolver(); s.parameters.num_workers=4; s.parameters.max_time_in_seconds=20; r=s.Solve(m); tried+=1
        if r==cp_model.UNKNOWN: unk+=1
        elif r==cp_model.INFEASIBLE: no+=1; print('NO',n,u,v,w,E,flush=True)
print(f'n={n} trees={K} pairs tried={tried} skipped by parity rule={law} impossible={no} undecided={unk}')
