# Candidate E by constraint solver.  For a tree and a leaf y: a graceful labelling in which every node is below all its neighbours or above
# all of them, except that at most ODD leaves point the wrong way (never y), and y can be deleted and its gap closed.
# near.py n trees seed seconds [kind] [ODD]   kinds: random lobster cat spider diam4 deg3 ; every class of leaves up to its parent is tried
import sys,random,time
from ortools.sat.python import cp_model
from concurrent.futures import ThreadPoolExecutor
def solve(n,edges,y,sec,odd=1,yodd=False,seed=0,workers=1):
    adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    col=[-1]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for w in adj[u]:
            if col[w]<0: col[w]=1-col[u]; st.append(w)
    m=cp_model.CpModel(); f=[m.NewIntVar(0,n-1,f"f{i}") for i in range(n)]; m.AddAllDifferent(f)
    b=[m.NewBoolVar("") for i in range(n)]; L=[];G=[]; O={}
    for i in range(n):
        if i==y: m.Add(b[i]==0)
        else: m.Add(f[i]>f[y]).OnlyEnforceIf(b[i]); m.Add(f[i]<f[y]).OnlyEnforceIf(b[i].Not())
    for a,c in edges:
        lo,hi=(a,c) if col[a]==0 else (c,a); l=m.NewIntVar(1,n-1,""); L.append(l); lf=a if len(adj[a])==1 else c if len(adj[c])==1 else None
        g=m.NewIntVar(1,n-2,"") if y not in (a,c) else None
        if lf is None or odd==0 or (lf==y and not yodd): m.Add(l==f[hi]-f[lo]); 
        else:
            o=m.NewBoolVar(""); O[lf]=o; m.Add(l==f[hi]-f[lo]).OnlyEnforceIf(o.Not()); m.Add(l==f[lo]-f[hi]).OnlyEnforceIf(o)
        if g is not None:
            G.append(g)
            if lf in O: m.Add(g==l-b[hi]+b[lo]).OnlyEnforceIf(O[lf].Not()); m.Add(g==l-b[lo]+b[hi]).OnlyEnforceIf(O[lf])
            else: m.Add(g==l-b[hi]+b[lo])
    m.AddAllDifferent(L); m.AddAllDifferent(G)
    if O: m.Add(sum(O.values())<=odd)
    for u in range(n):
        s=[w for w in adj[u] if len(adj[w])==1 and w!=y]
        for p,q in zip(s,s[1:]): m.Add(f[p]<f[q])
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=sec; S.parameters.num_workers=workers; S.parameters.random_seed=seed
    r=S.Solve(m)
    if r==cp_model.INFEASIBLE: return "NO",None,None
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): return "yes",[S.Value(x) for x in f],[z for z in O if S.Value(O[z])]
    return "open",None,None
def tree(kind,n,R):
    if kind=="random":
        P=[R.randrange(n) for _ in range(n-2)]; d=[1+P.count(i) for i in range(n)]; E=[]
        for x in P:
            l=min(i for i in range(n) if d[i]==1); E.append((l,x)); d[l]-=1; d[x]-=1
        a,b=[i for i in range(n) if d[i]==1]; return E+[(a,b)]
    if kind=="cat": s=R.randrange(3,max(4,n//2)); return [(i-1,i) for i in range(1,s)]+[(R.randrange(s),i) for i in range(s,n)]
    if kind=="lobster":
        s=max(3,n//5); E=[(i-1,i) for i in range(1,s)]; b=list(range(s,s+(n-s)//2)); return E+[(R.randrange(s),i) for i in b]+[(R.choice(b),i) for i in range(s+len(b),n)]
    if kind=="diam4": k=R.randrange(3,6); return [(0,i) for i in range(1,k+1)]+[(R.randrange(1,k+1),i) for i in range(k+1,n)]
    if kind=="spider":
        k=R.randrange(3,7); tip=[0]*k; E=[]
        for i in range(1,n): j=i-1 if i<=k else R.randrange(k); E.append((tip[j],i)); tip[j]=i
        return E
    if kind=="deg3":
        d=[0]*n; E=[]
        for i in range(1,n): p=R.choice([q for q in range(i) if d[q]<3]); E.append((p,i)); d[p]+=1; d[i]+=1
        return E
if __name__=="__main__":
    n,cnt,seed=map(int,sys.argv[1:4]); sec=float(sys.argv[4]); kind=sys.argv[5] if len(sys.argv)>5 else "random"; odd=int(sys.argv[6]) if len(sys.argv)>6 else 1
    R=random.Random(seed); jobs=[]
    for t in range(cnt):
        E=tree(kind,n,R); d=[0]*n; nb={}
        for a,b in E: d[a]+=1; d[b]+=1; nb.setdefault(a,[]).append(b); nb.setdefault(b,[]).append(a)
        seen=set()
        for y in range(n):
            if d[y]==1 and nb[y][0] not in seen: seen.add(nb[y][0]); jobs.append((t,E,y))
    t0=time.time(); res={}
    with ThreadPoolExecutor(4) as ex:
        for (t,E,y),r in zip(jobs,ex.map(lambda j:solve(n,j[1],j[2],sec,odd),jobs)):
            res.setdefault(t,[]).append(r[0])
            if r[0]=="NO": print("  NO:",E,"leaf",y)
    print(f"{kind} n={n} odd<={odd}: trees {cnt}, all leaves yes {sum(all(x=='yes' for x in v) for v in res.values())}, with a NO {sum('NO' in v for v in res.values())}; (tree, leaf) yes {sum(v.count('yes') for v in res.values())} of {len(jobs)}, open {sum(v.count('open') for v in res.values())}  {time.time()-t0:.0f}s")
