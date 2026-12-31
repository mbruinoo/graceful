"""Referee M1: the block of MIDDLE Lemma 6 at finite small eps: growing law (shift h) on [s,s+), constant band after, exchange eta*q at the soft edge,
two slopes (supported on u<=8), lower outer zone by hand, then the min-norm correction F+G+g on a core cut at u<=ucut, v<=vcut.  s = es/eps.  u=(t/s-1/2)/eps."""
import numpy as np
def run(lam,eps,eta,es=20,cut=(8.5,16.0),slopemax=8.0):
    s=es/eps; sp=(1+10*eps)*s; om=eps/20
    xs=eps*((np.arange(20000)+.5)/10000-1)
    mu=np.mean(1/(1+2*xs)); lo,hi=0,.25
    for _ in range(50):
        m=(lo+hi)/2; lo,hi=(m,hi) if (1-lam)*mu+lam*np.mean(1/(1+2*m+2*xs))>1 else (lo,m)
    h=lo; alpha=.5-eps-h
    tmin=int(alpha*s)-3; tmax=int(s*(.5+eps*13)); n=tmax-tmin+1
    t=np.arange(tmin,tmax+1); u=(t/s-.5)/eps
    zmin=int(np.ceil(s))
    def dist(x,z,off,W):
        xi=x-z/2-off
        return np.clip(np.minimum(xi+.5,W)-np.maximum(xi-.5,-W),0,None)/(2*W)
    def law(const_from):
        I=np.zeros(n);P=np.zeros(n);L=np.zeros(n)
        for z in range(zmin,int(2*s*(.5+eps*15))):
            W,off=(eps*z,h*z) if z<const_from else (eps*sp,0)
            I+=(1-lam)*dist(t,z,0,W); P+=lam/2*dist(t,z,-off,W); L+=lam/2*dist(t,z,off,W)
        return I,P,L
    I,P,L=law(sp); Ig,Pg,Lg=law(1e18)
    cst=I/2; f=Ig/2+Lg
    bump=lambda a,b:((u>=a)&(u<b)).astype(float)
    outer=bump(-1,-.8)-bump(.8,1.0); inner=-bump(-.5,-.1)+bump(.1,.5)
    inner-=inner.sum()/(np.abs(inner)>0).sum()*(np.abs(inner)>0)
    outer-=outer.sum()/(np.abs(outer)>0).sum()*(np.abs(outer)>0)
    q=outer+inner*(-((t-s/2)*outer).sum()/((t-s/2)*inner).sum())
    f=f+eta*q; r=lam/(1-lam)
    ucut,vcut=cut
    supp=(u>=-.8)&(u<=slopemax)
    slope=np.where(supp,f*(t-(f*t)[supp].sum()/f[supp].sum()),0)/s
    zz=np.arange(zmin,int(s*(1+eps*vcut))); nz=len(zz); zsl=(zz-zz.mean())/s
    def beta(t1,t2):
        c=cst+eta*q/2+t1*slope
        return 2*c-I, r*c-P, (f-c)-L, t2*zsl
    def mom(t1,t2):
        bI,bP,bL,gi=beta(t1,t2)
        return np.array([2*(bI*t).sum()-(gi*zz).sum(), 2*((bP+bL)*t).sum()+(gi*zz).sum()])
    m0=mom(0,0); A=np.column_stack([mom(1,0)-m0,mom(0,1)-m0]); t1,t2=np.linalg.solve(A,-m0)
    bI,bP,bL,gi=beta(t1,t2)
    counts=max(abs(v) for v in (bI.sum(),bP.sum(),bL.sum(),gi.sum()))
    xlo=int(np.ceil((alpha+4*om)*s)); xhi=int(s*(.5+eps*ucut))
    X,Y=np.meshgrid(np.arange(xlo,xhi+1),np.arange(xlo,xhi+1),indexing='ij'); Z=X+Y
    mask=(Z>=zz[0])&(Z<=zz[-1])&(np.abs(X-Y)<=1.8*eps*np.minimum(Z,sp))
    a,b=X[mask],Y[mask]; z=a+b
    W=np.where(z<sp,eps*z,eps*sp); off=np.where(z<sp,h*z,0)
    KI=(1-lam)*dist(a,z,0,W); KA=lam/2*dist(a,z,-off,W); KB=lam/2*dist(b,z,-off,W)
    nn=xhi-xlo+1; ia=a-xlo; ib=b-xlo; iz=z-zz[0]
    # lower outer zone by hand: each missing amount spread evenly over partners y in u in [1.2,4] at the other end
    nI=np.zeros((2,n));nP=np.zeros((2,n));nL=np.zeros((2,n));pI=np.zeros(nz);pL=np.zeros(nz)
    yl,yh=int(s*(.5+1.2*eps)),int(s*(.5+4*eps))
    for k in np.nonzero(t<xlo)[0]:
        ys=np.arange(yl,yh+1); j=ys-tmin; p=t[k]+ys-zz[0]; ok=p>=0; j,p=j[ok],p[ok]
        for side in(0,1):
            o=1-side
            for val,me,other,pl in((bI[k],nI,nI,None),(bP[k],nP,nL,pL),(bL[k],nL,nP,pL)):
                v=val/len(j); me[side,k]+=val; other[o,j]+=v
                if pl is None:
                    if side==0: pI[p]+=v          # an inner edge asked for at end 1 is the same kind of edge: counted below
                    else: pI[p]+=v
                else: pL[p]+=v
    sl=slice(xlo-tmin,xhi-tmin+1)
    bnI=[bI[sl]-nI[s_,sl] for s_ in(0,1)]; bnP=[bP[sl]-nP[s_,sl] for s_ in(0,1)]; bnL=[bL[sl]-nL[s_,sl] for s_ in(0,1)]
    bzI=gi-pI; bzL=-gi-pL
    def solve(cols,dims,rhs):
        N=sum(dims); o=np.cumsum([0]+list(dims)); M=np.zeros((N,N))
        for blk in cols:
            idx=[o[q_]+v for q_,v in blk]
            for i in idx:
                for j in idx: np.add.at(M,(i,j),1.)
        k=np.diag(M)>0
        phi=np.zeros(N); phi[k]=np.linalg.lstsq(M[np.ix_(k,k)],rhs[k],rcond=1e-11)[0]
        return [sum(phi[o[q_]+v] for q_,v in blk) for blk in cols], np.abs(M@phi-rhs).max()
    (dI,),r1=solve([[(0,ia),(1,ib),(2,iz)]],(nn,nn,nz),np.concatenate([bnI[0],bnI[1],bzI]))
    (dA,dB),r2=solve([[(0,ia),(3,ib),(4,iz)],[(2,ib),(1,ia),(4,iz)]],(nn,nn,nn,nn,nz),np.concatenate([bnP[0],bnL[0],bnP[1],bnL[1],bzL]))
    rat=[float(((K+D)[K>.5*K.max()]/K[K>.5*K.max()]).min()) for K,D in((KI,dI),(KA,dA),(KB,dB))]
    bm=max(np.abs(np.concatenate(bnI+bnP+bnL)).max(),np.abs(bzL).max(),np.abs(bzI).max())
    return dict(h=h/eps**2,tau=(t1,t2),counts=counts,resid=max(r1,r2),beta=bm,rat=rat)
if __name__=='__main__':
    import sys
    for eps in(.005,.001):
        for lam in(1/16,.15,.3):
            for eta in(0,lam/30,lam/10):
                o=run(lam,eps,eta)
                print('eps=%g lam=%.4f eta=%.4f: h/eps^2=%.2f slopes %.1e %.1e counts off %.0e residual %.0e | least kernel after/before (inner, parent-low, parent-high) %s'%(eps,lam,eta,o['h'],*o['tau'],o['counts'],o['resid'],['%.3f'%v for v in o['rat']]),flush=True)
