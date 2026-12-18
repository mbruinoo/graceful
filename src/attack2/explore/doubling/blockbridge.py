# Block construction for a bridge at scale, by CP-SAT.  Tree line format: tag root a b a b ...  (root = the bridge v).
# Find a graceful labelling with v=0 in which one half B sits on consecutive labels [g, g+q-1] and every bracket of the
# other half (plus v) crosses that block (so the rest is interlaced).  Tries both choices of which half is the block.
import sys,time
from ortools.sat.python import cp_model
line=[l for l in open(sys.argv[1]) if l.split()[0]==sys.argv[2]][0].split(); TL=float(sys.argv[3]) if len(sys.argv)>3 else 120
v=int(line[1]); e=list(map(int,line[2:])); E=[(e[i],e[i+1]) for i in range(0,len(e),2)]; n=len(E)+1; m=n-1
adj=[[] for _ in range(n)]
for a,b in E: adj[a].append(b); adj[b].append(a)
assert len(adj[v])==2
def comp(w):
    S={w}; st=[w]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y!=v and y not in S: S.add(y); st.append(y)
    return S
for bi in (0,1):
    b=adj[v][bi]; B=comp(b); q=len(B); A=set(range(n))-B-{v}; p=len(A)
    M=cp_model.CpModel(); lab=[M.NewIntVar(0,m,'l%d'%i) for i in range(n)]; M.AddAllDifferent(lab); M.Add(lab[v]==0)
    g=M.NewIntVar(1,min(q,p),'g')
    for x in B: M.Add(lab[x]>=g); M.Add(lab[x]<=g+q-1)
    M.Add(lab[b]==q)
    side={}
    for x in A:
        s=M.NewBoolVar('s%d'%x); side[x]=s      # s=1: right of the block
        M.Add(lab[x]>=g+q).OnlyEnforceIf(s); M.Add(lab[x]<=g-1).OnlyEnforceIf(s.Not())
    ds=[]
    for (x,y) in E:
        d=M.NewIntVar(1,m,'d'); M.AddAbsEquality(d,lab[x]-lab[y]); ds.append(d)
        if x in A and y in A: M.Add(side[x]!=side[y])
        elif (x==v and y in A) or (y==v and x in A): M.Add(side[y if x==v else x]==1)
    M.AddAllDifferent(ds)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=TL; S.parameters.num_workers=4; t=time.time(); r=S.Solve(M)
    print('%s n=%d bridge %d: block = half of size %d, other half %d: %s in %.0f s'%(sys.argv[2],n,v,q,p,S.StatusName(r),time.time()-t),flush=True)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        L=[S.Value(x) for x in lab]; assert sorted(abs(L[x]-L[y]) for x,y in E)==list(range(1,n)) and L[v]==0
        print('   verified graceful with 0 on the bridge; gap g=%d; labels:'%S.Value(g),L); break
