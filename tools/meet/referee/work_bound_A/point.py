# at q of the theorem (k=2,8,9,11): tilt onto a target at distance D, then f e(-eta t)/g averaged over the Gaussian
import numpy as np, itertools
from math import *
rng=np.random.default_rng(5)
def setup(k,d,q,mode):
    if d==1:
        if mode=='even': pats=[(z,) for z in range(k)]; cnt=np.full(k,q/k)
        else:   # skewed: mu = 1/2 exactly (half the weight on one pattern, rest even)
            pats=[(z,) for z in range(k)]; cnt=np.full(k,q/(2*k)); cnt[0]+=q/2
    else:
        pats=list(itertools.product(range(k),repeat=2))
        if mode=='even': cnt=np.full(k*k,q/k**2)
        else:  # every pattern q/(2k^2), the rest on one
            cnt=np.full(k*k,q/(2*k*k)); cnt[1]+=q/2
    V=np.zeros((len(pats),k,2*k))
    for i,z in enumerate(pats):
        for y in range(k):
            V[i,y,y]+=1
            for zi in z: V[i,y,k+(y-zi)%k]+=1
    B=[]
    for blk in (0,k):
        for j in range(1,k):
            v=np.zeros(2*k); v[blk:blk+j]=1; v[blk+j]=-j; B.append(v/np.linalg.norm(v))
    B=np.array(B).T
    return V@B, cnt
def stats(V,cnt,lam):
    a=V@lam; p=np.exp(a-a.max(1,keepdims=True)); p/=p.sum(1,keepdims=True)
    mean=np.einsum('zy,zyr->zr',p,V); Z=V-mean[:,None,:]
    Gam=np.einsum('z,zy,zyr,zys->rs',cnt,p,Z,Z)
    return p,mean,Z,Gam
for k in (2,8,9,11):
    for d in (1,2):
        for mode in ('even','skew'):
            n=ceil(1e7*k*k*log(16*k))+1; q=n/18; r=2*k-2
            V,cnt=setup(k,d,q,mode)
            D=sqrt(2*n)*(1+sqrt(log(16*k)))+sqrt(2*k)
            lam=np.zeros(r); p,mean,Z,G=stats(V,cnt,lam); EY0=cnt@mean
            u=rng.normal(size=r); t=EY0+D*u/np.linalg.norm(u)
            for it in range(30):
                p,mean,Z,G=stats(V,cnt,lam); lam+=np.linalg.solve(G,t-cnt@mean)
            p,mean,Z,G=stats(V,cnt,lam)
            gam=exp(-.5)*q/(2*k); ev=np.linalg.eigvalsh(G)
            C=np.linalg.cholesky(np.linalg.inv(G))
            N=400; h=rng.normal(size=(N,r))@C.T
            X=np.einsum('nr,zyr->nzy',h,Z,optimize=True)
            # log E e^{iX} computed stably: phi-1
            w=np.einsum('zy,nzy->nz',p,-2*np.sin(X/2)**2+1j*(np.sin(X)-X))
            tot=np.log1p(w)@cnt + 0.5*np.einsum('nr,rs,ns->n',h,G,h)
            ratio=np.exp(tot).mean()
            m3=np.einsum('zy,nzy->nz',p,X**3); m4=np.einsum('zy,nzy->nz',p,X**4)
            T2=((m3@cnt/6)**2).mean(); Q=(m4@cnt).mean()
            s=np.einsum('zyr,rs,zys->zy',Z,np.linalg.inv(G),Z).max()
            print("k=%d d=%d %s |lam|=%.3f(max %.3f) Gmin/gamma=%.2f trG/q=%.2f Re ratio=%.6f  ET2=%.2e(<=%.2e) EQ=%.2e(<=%.2e) s*=%.1e(<=%.1e)"%(
              k,d,mode,np.linalg.norm(lam),1/(4*sqrt(5)),ev.min()/gam,np.trace(G)/q,ratio.real,T2,s*r/2,Q,3*s*r,s,10/gam),flush=True)
