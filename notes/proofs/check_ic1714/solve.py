import sys
from ortools.sat.python import cp_model
def q(n,E,F):
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    col=[None]*n;col[0]=0;st=[0]
    while st:
        v=st.pop()
        for u in adj[v]:
            if col[u] is None: col[u]=1-col[v];st.append(u)
    sz=[col.count(0),col.count(1)]
    m=cp_model.CpModel()
    p=[m.NewIntVar(0,sz[col[v]]-1,f'p{v}') for v in range(n)]
    for c in (0,1): m.AddAllDifferent([p[v] for v in range(n) if col[v]==c])
    s=[m.NewIntVar(0,n-2,f's{i}') for i in range(len(E))]
    for i,(a,b) in enumerate(E): m.Add(s[i]==p[a]+p[b])
    m.AddAllDifferent(s)
    for v,end in F: m.Add(p[v]==(sz[col[v]]-1 if end else 0))
    S=cp_model.CpSolver(); S.parameters.num_workers=4; S.parameters.max_time_in_seconds=60
    r=S.Solve(m)
    return 1 if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else 0 if r==cp_model.INFEASIBLE else -1
