"""Direct check of the two steps of the lower bound on lines of paths, spiders and random trees; and the bent zigzag at N=4^m+1."""
import random
from fractions import Fraction as F
from zigzag import longest,bent,end
def steps(p):
    N=len(p)-1; deg=[0]*(N+1)
    for c in range(1,N+1): deg[c]+=1;deg[p[c]]+=1
    e=[0]+[c+p[c]-N for c in range(1,N+1)]; E=sum(x*x for x in e)
    assert 2*E==N*(N+1)+sum((deg[u]-2)*(2*u-N)**2 for u in range(N+1))
    pi=[0]+[abs(c-p[c]) for c in range(1,N+1)]; seen=set(); S=F(0)
    for c in range(1,N+1):
        if c in seen: continue
        z=[c];
        while pi[z[-1]]!=c: z.append(pi[z[-1]])
        seen|=set(z); a,b=F(1),F(0)                      # perfect orbit y -> s(2y-N) with the signs of this cycle
        s=[1 if x>=p[x] else -1 for x in z]
        for t in s: a,b=t*2*a,t*(2*b-N)
        y=b/(1-a)
        for x,t in zip(z,s): S+=(x-y)**2; y=t*(2*y-N)
    assert S<=E; return float(S/E) if E else 0
def rnd(N):
    f=list(range(N+1)); A=[[] for _ in f]
    def g(x):
        while f[x]!=x:x=f[x]
        return x
    for d in range(N,0,-1):
        u=random.choice([u for u in range(N+1-d) if g(u)!=g(u+d)]);f[g(u)]=g(u+d);A[u].append(u+d);A[u+d].append(u)
    p=[None]*(N+1);p[0]=0;q=[0]
    for x in q:
        for y in A[x]:
            if p[y] is None:p[y]=x;q.append(y)
    return p
random.seed(5); R=[steps(rnd(random.randint(3,70))) for _ in range(3000)]; print("random trees 3000 ok, largest ratio",round(max(R),3))
R=[steps(end(N)) for N in range(3,200)]; print("zigzags ok, largest ratio",round(max(R),3))
print("bent zigzag N=4^m+1:",[(4**m+1,a,longest(p)) for m in range(2,8) for a in range(4**m//3-1,4**m//3+4) for p in [bent(4**m+1,a)] if p])
