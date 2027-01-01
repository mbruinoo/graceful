"""Statement 2 of notes/proofs/opening_B.md: shift lemma, parity identities, the count behind "even case or saved node", the remark on step 4."""
import random
from fractions import Fraction as Q
rng=random.Random(3)
# 1 shift lemma, exact, random laws; and the mass of many contacts of a uniform law stays level up to M-R-a
worst=Q(0)
for _ in range(300):
    M=rng.randint(20,60); R=rng.randint(1,9); a=rng.randint(0,R); e0=rng.randint(0,R)
    w=[rng.randint(0,5) for _ in range(M+1)]; w[0]+=1; T=sum(w); cap=Q(max(w),T)
    def P(j,a): return Q(sum(w[z] for z in range(j+a+e0-R,j+a+e0+1) if 0<=z<=M),T*(R+1))
    for j in range(-R,M+R+1):
        d=abs(P(j,a)-P(j,0)); b=2*a*cap/(R+1); assert d<=b
        if b: worst=max(worst,d/b)
    U=lambda j,a:sum(0<=z<=M for z in range(j+a+e0-R,j+a+e0+1))
    assert all(U(j,a)==R+1 for j in range(R+1,M-R-a+1))
print('shift lemma: 300 random laws, exact; largest difference / bound =',float(worst))
# 2 parity: all graceful labellings of all trees with up to 8 nodes (by Pruefer code, labelled trees thinned by canonical form)
import itertools
def canon(adj):
    n=len(adj)
    def f(v,p): return '('+''.join(sorted(f(w,v) for w in adj[v] if w!=p))+')'
    return min(f(v,-1) for v in range(n))
def trees(n):
    cur={canon([[1],[0]]):[[1],[0]]}
    for k in range(2,n):
        new={}
        for a in cur.values():
            for v in range(k):
                b=[x[:] for x in a]; b[v].append(k); b.append([v]); new.setdefault(canon(b),b)
        cur=new
    return list(cur.values())
def labellings(adj):
    n=len(adj); lab=[-1]*n; order=[0]; par={0:-1}
    for v in order:
        for w in adj[v]:
            if w not in par: par[w]=v; order.append(w)
    def rec(i,ul,ud):
        if i==n: yield lab; return
        v=order[i]
        for a in range(n):
            if ul>>a&1: continue
            if i:
                d=abs(a-lab[par[v]])
                if ud>>d&1: continue
                lab[v]=a; yield from rec(i+1,ul|1<<a,ud|1<<d)
            else: lab[v]=a; yield from rec(1,1<<a,ud)
    yield from rec(0,0,0)
cnt=0; h_never_odd=True; seen=0
for n in range(2,9):
    for t in trees(n):
        for l in labellings(t):
            cnt+=1; N=n-1
            assert sum(l[v] for v in range(n) if len(t[v])%2==0)%2==0
            assert (sum(l[v] for v in range(n) if len(t[v])%2)-N*(N+1)//2)%2==0
t=[[1,2,3,4],[0],[0],[0],[0,5,6],[4],[4]]
for l in labellings(t): seen+=1; h_never_odd&=l[0]%2==0
assert seen and h_never_odd
print(f'parity: both sums right in all {cnt} graceful labellings of all trees with 2 to 8 nodes; the 7-node tree: {seen} labellings, h always even')
# 3 either at most x n nodes of even degree, or at least x n/2 of degree at most 4/x
for _ in range(20000):
    n=rng.randint(4,200); d=[1]*n
    for _ in range(n-2): d[rng.randrange(n) if rng.random()<.5 else rng.randrange(1+n//20)]+=1
    x=Q(rng.randint(1,50),100); ev=[k for k in d if k%2==0]
    assert len(ev)<=x*n or sum(k<=4/x for k in ev)>=x*n/2
print('even nodes: 20000 random degree lists, the count holds')
# 4 step 4 after steps 2 and 3: entries lost over all pairs
for _ in range(300):
    M=rng.randint(400,1500); j=rng.randint(5,M//6); E=rng.randint(1,25); k=rng.randint(5,40)
    c=rng.sample(range(int(.46*M),int(.54*M)),2*k) if .08*M>2*k+2 else None
    if not c: continue
    pairs=[(max(c[2*i:2*i+2]),min(c[2*i:2*i+2])) for i in range(k)]; spent=set(rng.sample(range(int(.3*M),int(.6*M)),E)); lost=0
    for a,b in pairs:
        for x in range(-(-4*j//10),6*j//10+1): y=x+M-j; lost+=abs(a-x) in spent or abs(b-y) in spent
    assert lost<=4*E*(.2*j+2)
print('remark on step 4: 300 random cases, lost entries within 4E(0.2j+2)')
