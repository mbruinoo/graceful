"""the one request CP-SAT could not finish whole (102 nodes, places 18 and 1): take end pieces off both ends by Tool 1 of
Statement D's file, solve each small part, assemble, test the whole from the definition"""
from small import *; import time
W='3333131113333313131131111131332211'; random.seed(int(sys.argv[1])); t0=time.time()
def peel(w,c0,p,q,i,j):
    x,y=w[:i],w[len(w)-j:]; cy=(c0+len(w)-j)%2
    A,B=struct(x),struct(y); col=[(c+c0)%2 for c in A[0]]+[(c+cy)%2 for c in B[0]]; o=len(A[0])
    ed=A[1]+[(a+o,b+o) for a,b in B[1]]; k=len(col); K=[col.count(0),col.count(1)]; m=cp_model.CpModel()
    if min(K)<1: return None
    v=[m.NewIntVar(0,K[c]-1,'') for c in col]
    for c in(0,1): m.AddAllDifferent([v[n] for n in range(k) if col[n]==c])
    s=[m.NewIntVar(0,k-3,'') for _ in ed]
    for z,(a,b) in zip(s,ed): m.Add(z==v[a]+v[b])
    m.AddAllDifferent(s); ex,sy=A[2][-1],B[2][0]+o; m.Add(v[A[2][0]]==p); m.Add(v[B[2][-1]+o]==q)
    P=m.NewIntVar(1,9,'');R=m.NewIntVar(1,9,'');f=m.NewBoolVar(''); a=K[col[ex]]-1-v[ex]; b=K[col[sy]]-1-v[sy]
    m.Add(P==a-1+f); m.Add(R==b-f); m.Add(P!=R); lo=m.NewBoolVar(''); m.Add(P<=4).OnlyEnforceIf(lo); m.Add(R<=4).OnlyEnforceIf(lo.Not())
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=2; S.parameters.num_workers=2; S.parameters.random_seed=random.randint(0,9**6)
    if S.Solve(m) not in(cp_model.OPTIMAL,cp_model.FEASIBLE): return None
    vv=[S.Value(z) for z in v]; return vv[:o],vv[o:],K,S.Value(P),S.Value(R)
def go(w,c0,p,q):
    """places for the word w, first spine node of colour c0"""
    if time.time()-t0>85: return None
    if nodes(w)<=40:
        r=solve(w,p,q,8); return None if isinstance(r,str) else r
    for _ in range(12):
        i,j=random.randint(1,7),random.randint(1,7)
        if i+j>len(w)-3: continue
        r=peel(w,c0,p,q,i,j)
        if r is None: continue
        X,Y,K,P,R=r; M=go(w[i:len(w)-j],(c0+i)%2,P,R)
        if M is None: continue
        col=[(c+c0+i)%2 for c in struct(w[i:len(w)-j])[0]]
        return X+[z+K[c] for z,c in zip(M,col)]+Y
r=go(W,0,18,1)
if r is None: print('not found')
else:
    col,ed,sp=struct(W); n=len(col)
    for c in(0,1): assert sorted(z for z,k in zip(r,col) if k==c)==list(range(col.count(c)))
    assert sorted(r[a]+r[b] for a,b in ed)==list(range(n-1)) and r[sp[0]]==18 and r[sp[-1]]==1
    print(n,'nodes: labelled',r)
