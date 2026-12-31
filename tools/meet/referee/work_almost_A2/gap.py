"""Referee A2: Lemma 2 with long lengths (Theorem 3): eigenvalues of L (normalised) with free long lengths present, weights scaled to sums 1."""
import numpy as np, sys
q=float(sys.argv[1])  # density of each random set; 1 = the averaged system
for N in(301,601,901) if q==1 else (501,801,1101):
    rg=np.random.default_rng(N);U=N//300 if q==1 else 1
    r=rg.random(N+1);num=np.arange(N+1);inside=(num>21*U)&(num<N-21*U)
    A=num[inside&(r<q)];Y=num[inside&(r>1-q)];l=np.arange(1,N-64*U);D=l[rg.random(len(l))<q]
    n=len(A)+len(Y)+len(D);di={d:i for i,d in enumerate(D)};T=[]
    for i,a in enumerate(A):
        for j,y in enumerate(Y):
            d=abs(int(a)-int(y))
            if d in di and (d<=N//2 or abs(min(a,y)-(N-max(a,y)))<=35*U):T.append((i,len(A)+j,len(A)+len(Y)+di[d]))
    T=np.array(T);w=np.ones(len(T))/len(T)
    tgt=np.r_[np.ones(len(A))/len(A),np.ones(len(Y))/len(Y),np.ones(len(D))/len(D)]
    for _ in range(400):
        for c in range(3):
            s=np.bincount(T[:,c],w,n);w=w*(tgt[T[:,c]]/s[T[:,c]])
    M=np.zeros((n,n))
    for a in range(3):
        for b in range(3):np.add.at(M,(T[:,a],T[:,b]),w)
    dg=np.diag(M)**-.5;ev=np.linalg.eigvalsh(M*dg[:,None]*dg[None])
    lg=(D>N//2).sum();print('N',N,'long free lengths',lg,'of',len(D),'min triples at a long length',np.bincount(T[:,2],minlength=n)[len(A)+len(Y):][D>N//2].min(),'smallest eigenvalues',ev[:4].round(4))
