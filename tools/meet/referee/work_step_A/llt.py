# 2e: exact law of Y (convolution, floats) against k(2pi)^-(k-1) det^-1/2 exp(-q/2), and support = coset of Lambda
import math,random,itertools
def run(k,delta,s,N,seed,skew=False):
    rng=random.Random(seed)
    pats=list(itertools.product(range(k),repeat=delta))
    # every kind a constant fraction; skewed frequencies on request
    Z=[pats[i%len(pats)] for i in range(len(pats)*2)]
    Z+=[rng.choice(pats[:max(1,len(pats)//3)] if skew else pats) for _ in range(N-len(Z))]
    drop=(k-1,2*k-1); keep=[i for i in range(2*k) if i not in drop]; D=len(keep)
    def v(y,z):
        a=[0]*(2*k); a[y]+=1
        for zi in z: a[k+(s*(y-zi))%k]+=1
        return tuple(a[i] for i in keep)
    P={(0,)*D:1.0}; mean=[0.0]*D; cov=[[0.0]*D for _ in range(D)]
    for z in Z:
        vs=[v(y,z) for y in range(k)]
        Q={}
        for t,p in P.items():
            for u in vs:
                key=tuple(map(int.__add__,t,u)); Q[key]=Q.get(key,0)+p/k
        P=Q
        mu=[sum(u[i] for u in vs)/k for i in range(D)]
        for i in range(D):
            mean[i]+=mu[i]
            for j in range(D): cov[i][j]+=sum((u[i]-mu[i])*(u[j]-mu[j]) for u in vs)/k
    # inverse and determinant
    M=[cov[i][:]+[float(i==j) for j in range(D)] for i in range(D)]; det=1.0
    for c in range(D):
        p=max(range(c,D),key=lambda r:abs(M[r][c])); 
        if p!=c: M[c],M[p]=M[p],M[c]; det=-det
        det*=M[c][c]; M[c]=[x/M[c][c] for x in M[c]]
        for r in range(D):
            if r!=c: M[r]=[x-M[r][c]*y for x,y in zip(M[r],M[c])]
    inv=[r[D:] for r in M]
    rat=[]; gmax=k*(2*math.pi)**(-D/2)/det**.5
    for t,p in P.items():
        d=[a-b for a,b in zip(t,mean)]
        q=sum(d[i]*inv[i][j]*d[j] for i in range(D) for j in range(D))
        if q<D: rat.append(p/(gmax*math.exp(-q/2)))
    print('k=%d delta=%d s=%+d |I|=%d skew=%d: P/gaussian over central points min %.3f max %.3f (%d pts), det>0 %s'%(k,delta,s,len(Z),skew,min(rat),max(rat),len(rat),det>0),flush=True)
for N in (20,80,320): run(2,1,1,N,1)
for N in (20,80,320): run(2,2,-1,N,1,True)
for N in (20,40,80): run(3,1,1,N,1)
for N in (20,40,60): run(3,2,1,N,1,True)
for N in (16,32): run(4,1,-1,N,1)
