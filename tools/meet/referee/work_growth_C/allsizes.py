"""The all-sizes certificates of cycle_A, re-derived and re-tested (exact whole numbers, own code).   allsizes.py [cert ...]
Slot x of 1..N goes to block ceil(xB/N); slot 0 as a parent is booked in block 1.  Proved in growth_C.md:
  leaves >= (1/S) * sum over slots x of g(block x),  g = a+b,  for every tree with all cycles <= k on slots 0..N."""
import json,sys,glob,random
from fractions import Fraction as F
import numpy as np
def heaviest(k,B,a,b):
    NEG=-10**14; W=np.full((B+1,B+1),NEG,dtype=np.int64)
    for i in range(1,B+1):
        for j in range(1,B+1):
            q=[b[p] for p in (i+j-1,i+j,i-j,i-j+1) if 1<=p<=B]
            if q: W[i,j]=a[i]+max(q)
    v=NEG
    # one start block at a time, forward vectors (no matrix powers): walk i0 -> ... -> i0
    X=W[1:,:].copy(); v=max(v,int(X[np.arange(B),np.arange(1,B+1)].max()))
    for L in range(2,k+1):
        X=np.stack([(X+W[:,d][None,:]).max(1) for d in range(B+1)],1); v=max(v,int(X[np.arange(B),np.arange(1,B+1)].max()))
    return v
def blocks_ok():                       # the four-block rule, exhaustively
    for B in (1,2,3,5,8,13,128):
        for N in range(1,41):
            bl=lambda x:-(-x*B//N)
            for c in range(1,N+1):
                for d in range(1,N+1):
                    i,j=bl(c),bl(d)
                    if c+d<=N: assert bl(c+d) in (i+j-1,i+j)
                    if c>d: assert bl(c-d) in (i-j,i-j+1)
                    if c==d: assert i-j+1==1
    print("four-block rule: ok")
def rline(N,R,thin):                   # random graceful line, parents; thin: prefers feet of degree < 2
    f=list(range(N+1)); dg=[0]*(N+1); g=[[] for _ in f]
    for d in range(N,0,-1):
        o=[u for u in range(N+1-d) if f[u]!=f[u+d]]
        if thin: m=min(max(0,dg[u]-1)+max(0,dg[u+d]-1) for u in o); o=[u for u in o if max(0,dg[u]-1)+max(0,dg[u+d]-1)==m]
        u=R.choice(o); a,b=f[u],f[u+d]; f=[a if x==b else x for x in f]; dg[u]+=1;dg[u+d]+=1; g[u].append(u+d);g[u+d].append(u)
    p=[-1]*(N+1); p[0]=0; q=[0]
    for x in q:
        for y in g[x]:
            if p[y]<0: p[y]=x;q.append(y)
    return p,sum(x==1 for x in dg)
if __name__=="__main__":
    blocks_ok(); R=random.Random(3)
    for f in sys.argv[1:] or sorted(glob.glob("../work_cycle_A/cert/k?_all.json")):
        z=json.load(open(f)); k,B,S=z["k"],z["N"],z["S"]; a=[0]+z["a"]; b=z["b"]; assert z["mode"]=="fuzzy" and len(a)==B+1==len(b) and max(b)<=0 and min(b)>=-S
        w=heaviest(k,B,a,b); assert w<=0
        g=[0]+[a[i]+b[i] for i in range(1,B+1)]; T=sum(g); tv=sum(abs(g[i+1]-g[i]) for i in range(1,B))
        G=lambda N:sum(g[-(-x*B//N)] for x in range(1,N+1))
        Gf=lambda N:sum(g[i]*(i*N//B-(i-1)*N//B) for i in range(1,B+1)); assert all(G(N)==Gf(N) for N in range(1,300))
        s=F(T,S*B); t=F(tv,S)          # leaves >= s N - t = s n - (s+t)
        def first(l):                  # least n with G(N) > l S for all N >= n-1
            tail=int((l+t)/s)+1; return 1+max([N for N in range(1,tail+1) if Gf(N)<=l*S],default=0)+1
        print(f"bound {k}: {B} blocks, heaviest walk {w}; leaves >= {float(s):.6f} n - {float(s+t):.3f}; (rounded sum, exact) no tree with at most 2/3/10 leaves from n = {first(2)}/{first(3)}/{first(10)}",flush=True)
        q=0
        for N in [R.randint(5,90) for _ in range(150)]:      # leaf rule in its general weighted form, on lines with cycles of any length:
            p,l=rline(N,R,R.random()<.7); bl=lambda x:-(-x*B//N) if x else 1; seen=set(); hv=0   # sum of g <= S*leaves + weight of the cycles
            for c in range(1,N+1):
                if c in seen: continue
                x=c;u=0;L=0
                while x not in seen: seen.add(x);u+=a[bl(x)]+b[bl(p[x])];L+=1;x=abs(x-p[x])
                if L<=k: assert u<=0; q+=1
                hv+=u
            assert G(N)-hv<=S*l
        print(f"   150 random lines: every one of {q} short cycles weighs <= 0, booking inequality holds")
