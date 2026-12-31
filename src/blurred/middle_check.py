"""MIDDLE.md: the last stage in one law.  Grid of all numbers 0..N, places z >= s (length N-z); units: s = N/6 here (N/200 in the proof), offsets uniform within +-e*s.
1. Modes: numbers of zero eigenvalues of the quadratic form for inner edges and for leaf edges.  Expected before the run: 1 and 2 (counts only), when the band runs through the middle;
   2 more or so (4 for leaves, 3 for inner) when it is stopped before the middle.
2. The law: growing-width law on [s,s(1+k)), constant width after, then the smallest exact correction on the core.  Expected: least kernel entry on the core stays positive.
   (A first form kept the inner shares and the place shares fixed: then the sum mode is not steered and the correction was about 20 to 40 times the kernel.  So the two slopes of the proof are needed.)"""
import numpy as np
def band(N,s,top,w):
    x=np.arange(N+1);X,Y=np.meshgrid(x,x,indexing='ij');Z=N-(Y-X)          # X low end, Y high end of the edge, X<Y
    return (Y>X)&(Z>=s)&(Z<top)&(np.abs(X-(N-Y))<=w)
def modes(N,s,top,w):
    B=band(N,s,top,w);a,b=np.nonzero(B);l=b-a;n=N+1;out=[]
    for leaf in(0,1):
        E=[(a,b,l)] if not leaf else [(a,n+b,n+l),(b,n+a,n+l)];off=n*(1+leaf);M=np.zeros((off+N+1,)*2)
        for u,v,q in E:
            q=q-(n if leaf else 0)+off
            for i in(u,v,q):
                for j in(u,v,q): np.add.at(M,(i,j),1.)
        d=np.diag(M).copy();k=d>0;M=M[np.ix_(k,k)]/np.sqrt(np.outer(d[k],d[k]));e=np.linalg.eigvalsh(M);out.append((int((e<1e-9).sum()),e[e>1e-9][0]))
    return out
for N in(120,240,360):
    s=N//6;w=N/15;print('N=%d: to the middle: inner %d zero modes (next %.1e), leaf %d (next %.1e)'%((N,)+sum(map(tuple,modes(N,s,N,w)),())),'; stopped before the middle: inner %d, leaf %d'%tuple(m[0] for m in modes(N,s,2*N//3,w)))
def law(N,s,e,lam):
    x=np.arange(N+1);X,Y=np.meshgrid(x,x,indexing='ij');Z=N-(Y-X);k=10*e;s2=s*(1+k)
    from math import log
    F=lambda h:(1-lam)*log((1+2*e)/(1-2*e))/(4*e)+lam*log((1+2*h+2*e)/(1+2*h-2*e))/(4*e)-1
    lo,hi=0,.25
    for _ in range(60): m=(lo+hi)/2;lo,hi=(m,hi) if F(m)>0 else (lo,m)
    h=lo;T,Q=X.astype(float),(N-Y).astype(float);ok=(Y>X)&(Z>=s);g=ok&(Z<s2);c=ok&(Z>=s2)
    def soft(o,wd): return np.clip(wd+.5-np.abs(o),0,1)
    def norm(K,tot):
        S=np.zeros(N+1);np.add.at(S,Y[ok]-X[ok],K[ok]);R=np.zeros_like(K);R[ok]=K[ok]*tot/np.maximum(S[Y[ok]-X[ok]],1e-300);return R
    wz=np.where(g,e*Z,e*s2);hz=np.where(g,h*Z,0)
    I=norm(ok*soft((T-Q)/2,wz),1-lam);A=norm(ok*soft((Q-T)/2-hz,wz),lam/2);B=norm(ok*soft((T-Q)/2-hz,wz),lam/2)   # A: parent low; B: parent high
    cin=(I.sum(1)+I.sum(0))/2;par=A.sum(1)+B.sum(0);leaf=A.sum(0)+B.sum(1);tot=cin+leaf
    t=np.minimum(x,N-x);free=np.where(t>.5*s2*(1-2*e)-1,1.,np.minimum(1,tot));P=tot>.05;mid=np.abs(tot-free)[P].max()
    nz=int((np.bincount((Y[ok]-X[ok]),minlength=N+1)>0).sum());ra=P&(free<1);free=np.where(P,free,0);free[ra]*=1+(nz-free.sum())/free[ra].sum()   # as many numbers as places
    r=lam/(1-lam);core=ok&(np.abs(T-Q)/2<=.9*wz)&P[X]&P[Y];a,b=np.nonzero(core);L=b-a;n=N+1;m=len(a)
    # unknown: changes of the three kernels on the core, relative to their mean; conditions: parents = r*inner nodes, leaves + inner nodes = free, all lengths once
    C=np.zeros((3*n,3*m));k=np.arange(m)
    for e_ in(a,b): np.add.at(C,(e_,k),-r/2);np.add.at(C,(n+e_,k),.5)
    np.add.at(C,(a,m+k),1);np.add.at(C,(n+b,m+k),1);np.add.at(C,(b,2*m+k),1);np.add.at(C,(n+a,2*m+k),1)
    for q in range(3): np.add.at(C,(2*n+L,q*m+k),1)
    base=np.concatenate([I[a,b],A[a,b],B[a,b]]);W=np.concatenate([np.full(m,K[a,b].mean()) for K in(I,A,B)])
    beta=np.concatenate([np.where(P,r*cin-par,0),np.where(P,free-cin-leaf,0),np.zeros(n)]);lost=~P;S=np.zeros(n);np.add.at(S,Y[ok]-X[ok],(I+A+B)[ok]);beta[2*n:]=np.where(S>0,1-S,0)
    u,*_=np.linalg.lstsq((C*W)@C.T,beta,rcond=1e-11);v=W*(C.T@u);R=np.abs(C@v-beta);c2=(cin+(np.bincount(a,v[:m],n)+np.bincount(b,v[:m],n))/2)[P]/free[P]
    print('N=%d s=%d e=%.3f leaf share %.2f: numbers off by at most %.3f before; rest after correction %.0e; least core entry / mean: before %s, after %s; inner share of a number %.2f to %.2f'%(N,s,e,lam,mid,R.max(),' '.join('%.2f'%(base[q*m:q*m+m].min()/W[q*m]) for q in range(3)),' '.join('%.2f'%((base+v)[q*m:q*m+m].min()/W[q*m]) for q in range(3)),c2.min(),c2.max()))
for N,s,e,lam in((400,130,.05,.3),(700,230,.05,.3),(700,230,.03,.3),(900,300,.03,.2)): law(N,s,e,lam)
