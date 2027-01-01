"""fill.py mult M : lead 1. For every tree T' on m<=M nodes, v on 0, N=2m-1, rule x -> +-a x mod N (a prime to N):
 how many trees T on N nodes (T' inside, v on 0) can be completed for EVERY labelling of T' with v on 0?
fill.py legsat T F : the same by CP-SAT, q = t-1 .. F*t.
fill.py legs Q T : t = edges of the unknown tree at v (numbers and lengths k,2k,..,tk free), q legs of 2 nodes at v: smallest k that works."""
import sys
from math import gcd
def find(p,x):
    while p[x]!=x: x=p[x]
    return x
def trees(n):
    def rec(l,E,p):
        if l==0: yield tuple(E); return
        for a in range(n-l):
            x,y=find(p,a),find(p,a+l)
            if x!=y: q=p[:];q[x]=y; yield from rec(l-1,E+[(a,a+l)],q)
    yield from rec(n-1,[],list(range(n)))
def enc(adj,v,p,mark=()):
    return "("+("*" if v in mark else "")+"".join(sorted(enc(adj,w,v,mark) for w in adj[v] if w!=p))+")"
def adjof(E):
    a={}
    for x,y in E:a.setdefault(x,[]).append(y);a.setdefault(y,[]).append(x)
    return a
def mult(M):
    for m in range(3,M+1):
        N=2*m-1; by={}
        for E in trees(m): by.setdefault(enc(adjof(E),0,-1),[]).append(E)
        for a in range(1,N):
            if gcd(a,N)>1 or a in (1,N-1): continue
            out=[]
            for name,Ls in sorted(by.items()):
                inter=None
                for E in Ls:
                    F=[((a*x)%N,(a*y)%N) for x,y in E]; used={abs(x-y) for x,y in F}; assert len(used)==m-1
                    free=[l for l in range(1,N) if l not in used]; S=set(); mark={x for e in F for x in e}; p=list(range(N))
                    for x,y in F: p[find(p,x)]=find(p,y)
                    def rec(i,G,p):
                        if i==len(free): S.add(enc(adjof(G),0,-1,mark));return
                        for q in range(N-free[i]):
                            x,y=find(p,q),find(p,q+free[i])
                            if x!=y: r=p[:];r[x]=y;rec(i+1,G+[(q,q+free[i])],r)
                    rec(0,F,p); inter=S if inter is None else inter&S
                    if not inter: break
                out.append("%s %d labellings: %d"%(name,len(Ls),len(inter))+(" e.g. "+min(inter,key=len) if inter else ""))
            print("m",m,"a",a,"|"," ; ".join(out),flush=True)
def legs(Q,T):
    def solve(q,t,k):
        n=t+2*q
        if k*t>n: return False
        num={x for x in range(1,n+1) if x%k or x>k*t} if t else set(range(1,n+1)); ln=set(num); cnt=[0]
        def go():
            cnt[0]+=1
            if cnt[0]>200000: raise TimeoutError
            if not num: return True
            z=max(num)
            for a,b in [(z,b) for b in num if b!=z]+[(a,z) for a in num if a!=z]:
                l=abs(a-b)
                if a in ln and l in ln and l!=a:
                    num.difference_update((a,b));ln.difference_update((a,l))
                    if go(): return True
                    num.update((a,b));ln.update((a,l))
            return False
        return go()
    print("rows t, columns q=1..%d: smallest k; - none; ? not settled"%Q)
    for t in range(1,T+1):
        row=[]
        for q in range(1,Q+1):
            r="-"
            for k in range(1,(t+2*q)//t+1):
                try:
                    if solve(q,t,k): r=str(k);break
                except TimeoutError: r="?"
            row.append(r)
        print("t=%d:"%t," ".join("%2s"%x for x in row),flush=True)
def legsat(T,F):
    """for t<=T and q = t-1 .. F*t: some k>=1 with a hole at v for q legs of 2 (CP-SAT)"""
    from ortools.sat.python import cp_model
    for t in range(1,T+1):
        row=[]
        for q in range(max(1,t-1),F*t+1):
            n=t+2*q; r="-"
            for k in range(1,n//t+1):
                Z=[x for x in range(1,n+1) if x%k or x>k*t]; S=set(Z)
                M=cp_model.CpModel(); use={}
                for a in Z:
                    for b in Z:
                        if a!=b and abs(a-b) in S and abs(a-b)!=a: use[a,b]=M.NewBoolVar("")
                num={z:[] for z in Z}; ln={z:[] for z in Z}
                for (a,b),x in use.items(): num[a].append(x);num[b].append(x);ln[a].append(x);ln[abs(a-b)].append(x)
                for z in Z: M.AddExactlyOne(num[z]);M.AddExactlyOne(ln[z])
                s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=10
                c=s.Solve(M)
                if c in (cp_model.OPTIMAL,cp_model.FEASIBLE):
                    N=[z for z in Z]; A=[p for p,x in use.items() if s.Value(x)]
                    assert sorted(y for p in A for y in p)==Z==sorted(y for a,b in A for y in (a,abs(a-b)))
                    r=str(k);break
                if c==cp_model.UNKNOWN: r="?"
            row.append("%d:%s"%(q,r))
        print("t=%d  q:k "%t," ".join(row),flush=True)
if sys.argv[1]=="legsat": legsat(int(sys.argv[2]),int(sys.argv[3]))
elif sys.argv[1]=="mult": mult(int(sys.argv[2]))
else: legs(int(sys.argv[2]),int(sys.argv[3]))
