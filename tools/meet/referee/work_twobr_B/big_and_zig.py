# Referee twobr_B: random large lines run to the star; the zigzag; folds and unfolds; powers of 5 and 11.
import random, sys
def par(N,E):
    A=[[] for _ in range(N+1)]
    for d,x in E.items(): A[x].append(x+d); A[x+d].append(x)
    p={0:None}; q=[0]
    for u in q:
        for w in A[u]:
            if w not in p: p[w]=u; q.append(w)
    return p if len(q)==N+1 else None
def rnd(N,rg):
    # random graceful line of a tree: longest first with random restarts of conflicting brackets (local repair)
    while True:
        comp=list(range(N+1)); E={}; ok=True
        for d in range(N,0,-1):
            c=[x for x in range(N+1-d) if comp[x]!=comp[x+d]]
            if not c: ok=False;break
            x=rg.choice(c);E[d]=x;a,b=comp[x],comp[x+d];comp=[a if t==b else t for t in comp]
        if ok: return E
def branch(p,x):
    C=set()
    for c in p:
        y=c
        while y is not None:
            if y==x: C.add(c);break
            y=p[y]
    return C
def step(N,E,p):
    pi={c:abs(c-p[c]) for c in p if c}; inv={l:c for c,l in pi.items()}
    mu=min(c for c in pi if p[c]!=0); a=inv[mu]; x=inv[a]; F=dict(E); F[a]=0; C=branch(p,x)
    if a not in C: F[mu]=min(C)-mu; assert F[mu]>=0 and F[mu] not in C
    return F
rg=random.Random(7); L=S=0; worst=0
for N,k in((11,400),(39,300),(99,60),(249,8)):
    for _ in range(k):
        E=rnd(N,rg);L+=1;p=par(N,E);d0=d=sum(p[c]==0 for c in p if c);t=0
        while d<N:
            F=step(N,E,p); q=par(N,F); assert q and sorted(F)==list(range(1,N+1)) and all(0<=F[i]<=N-i for i in F)
            assert sum(F[i]!=E[i] for i in F)<=2 and all(q[c]==0 for c in p if p[c]==0)
            e=sum(q[c]==0 for c in q if c); assert e>d; E,p,d=F,q,e; t+=1
        assert t<=N-d0; S+=t; worst=max(worst,t/(N-d0) if N>d0 else 0)
print("random lines",L,"steps",S,"0 bad; largest steps/(N-deg)",round(worst,3))
def loops(N,p):
    pi={c:abs(c-p[c]) for c in p if c}; s=set(); r=[]
    for c in pi:
        if c in s: continue
        z=[]
        while c not in s: s.add(c); z.append(c); c=pi[c]
        r.append(z)
    return pi,r
bad=[]; tab={}
for N in range(1,400):
    E={}; lo,hi=0,N
    for d in range(N,0,-1):
        E[d]=lo
        if (N-d)%2==0: lo+=1
        else: hi-=1
    assert all(E[d]+d<=N for d in E)
    p=par(N,E); pi,r=loops(N,p); M=2*N-1
    for j in range(N): # pi in terms of j
        j2=N-pi[N-j]; assert j2==(2*j if 2*j<=N-1 else M-2*j)
    k=1
    while (pow(2,k,M)-1)%M and (pow(2,k,M)+1)%M: k+=1
    tab[N]=max(map(len,r)); assert tab[N]==k,(N,k)
    # peel the far end leaf and close the gap: again the zigzag, one shorter
    if N>1:
        ch=set(p.values()); y=[c for c in p if c and c not in ch]; assert len(y)==1; y=y[0]
        g=lambda c:c-(c>y); assert sorted(abs(g(c)-g(p[c])) for c in p if c and c!=y)==list(range(1,N))
print("zigzag N=1..399: pi is doubling, longest loop = least k with 2^k = +-1 mod 2N-1, far leaf peels")
print("N=2^s :",[(2**s,tab[2**s],s+1) for s in range(0,9)])
print("N=2^s+1:",[(2**s+1,tab[2**s+1]) for s in range(0,9)])
print("least k - (1+log2(N-1)) never negative:",all(2**(tab[N]-1)>=N-1 for N in tab))
print("k > 0.79 N:",[N for N in tab if tab[N]>0.79*N][:12], "| k = N-1:",[N for N in tab if tab[N]==N-1][:12],"| k>=N:",[N for N in tab if tab[N]>=N])
for q in (5,11):
    for s in range(1,7):
        M=q**s;N=(M+1)//2;v=2;k=1
        while v not in(1,M-1): v=v*2%M;k+=1
        print(q,s,"N",N,"k",k,"ratio",round(k/N,4),"predicted",(q-1)//2*q**(s-1))
