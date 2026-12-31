# one stage's law for real numbers (referee A1): restricted law of SCALES Prop. 1, exchange, Lemma 3 solve.
import numpy as np, sys
from scipy.optimize import brentq
lam=.25
REPLACE=False
def setup(eps):
    k=10*eps; mu=np.log((1+2*eps)/(1-2*eps))/(4*eps)
    E=lambda h: np.log((1+2*h+2*eps)/(1+2*h-2*eps))/(4*eps)
    h=brentq(lambda h:(1-lam)*mu+lam*E(h)-1,0,.25)
    return k,h,mu
def dens(t,eps,h,k,n=4000):
    xi=eps*((np.arange(n)+.5)/n*2-1); t=np.atleast_1d(t)[:,None]
    def part(off,wt):   # end at fraction off of the place
        z=t/off; return (wt/off*((z>=1)&(z<1+k))).mean(1)
    q=part(.5-xi,1-lam); p=part(.5-h-xi,lam/2); l=part(.5+h+xi,lam/2)
    return q/2,p,l        # c*, parents, leaf ends   (per end)

def build(s,eps,eta,seed,e0=0.0,verbose=True,steer=True):
    R=np.random.default_rng(seed); k,h,mu=setup(eps); w=eps/20
    al=.5-eps-h; be=(1+k)*(.5+eps+h); ce=(al+be/(1+k))/2; half=(be/(1+k)-al)/2
    d=half-2*w; dp=2*w
    def q(t):
        v=t-ce
        o=1.0*((v>=-half)&(v<-half+4*w)) - 1.0*((v>half-4*w)&(v<=half))
        o+= -(d/dp)*((v>=-4*w)&(v<0)) + (d/dp)*((v>=0)&(v<4*w))
        return o
    Q=lambda t:q(t)-q(t/(1+k))
    t=np.arange(int(np.ceil(al*s)),int(be*s)+1); x=t/s
    c,p,l=dens(x,eps,h,k,1500); c=c+eta*Q(x)/2; U=dens(x,eps,h,k,1500)[0]+l+eta*Q(x)
    if U.min()<-1e-12 or c.min()<-1e-12: print("  negative U/c after exchange",U.min(),c.min())
    U=np.clip(U,0,1)
    def pick():
        m=R.random(len(t))<U
        m&=R.random(len(t))>=e0
        return m&(U>1e-9)
    ml_,mh_=pick(),pick()
    L,H=t[ml_],t[mh_]; cL=(c/np.where(U>0,U,1))[ml_]; cH=(c/np.where(U>0,U,1))[mh_]
    Z=np.arange(int(s),int(np.ceil((1+k)*s))); Z=Z[R.random(len(Z))>=e0]
    mid=int(s*(1+k/2))
    m=int(round(s*((1+k/2)*0) )) if False else None
    cf=np.linspace(al,be,4001); cc=dens(cf,eps,h,k,1500)[0]+eta*Q(cf)/2
    m=int(round(s*cc.mean()*(be-al)))
    nl,nh,M=len(L)-m,len(H)-m,len(Z)-(len(L)-m)-(len(H)-m)
    z=Z.astype(float); i=np.full(len(Z),1-lam)
    cL=cL+(m-cL.sum())/len(L); cH=cH+(m-cH.sum())/len(H); i=i+(M-i.sum())/len(Z)
    a=M/m; bl=nh/m; bh=nl/m      # bl: leaves per low inner node
    def eqs():
        inner=a*(cL@L)+a*(cH@H)-i@z
        leaf=bl*(cL@L)+bh*(cH@H)+((1-cL)@L)+((1-cH)@H)-((1-i)@z)
        return inner,leaf
    e_in,e_lf=eqs(); t1=t2=0
    if steer:
        dL=L-L.mean(); dH=H-H.mean(); dz=z-z.mean()
        coef=(a+bl-1)*(dL@L)+(a+bh-1)*(dH@H)
        t1=-(e_in+e_lf)/coef; cL=cL+t1*dL; cH=cH+t1*dH
        t2=eqs()[0]/(dz@z); i=i+t2*dz
    r_in,r_lf=eqs()
    nL,nH,nZ=len(L),len(H),len(Z)
    X,Y=L[:,None].astype(float),H[None,:].astype(float); S=X+Y
    zidx=-np.ones(int((1+k)*s*3)+10,int); zidx[Z]=np.arange(nZ); zz=zidx[(L[:,None]+H[None,:])]
    present=zz>=0
    ULv=U[ml_][:,None]; UHv=U[mh_][None,:]
    KI=np.where(present&(np.abs(Y-X)/(2*S)<=eps),(1-lam)/(2*eps*S/s),0)/(s*ULv*UHv)
    K1=np.where(present&(np.abs((Y-X)/(2*S)-h)<=eps),(lam/2)/(2*eps*S/s),0)/(s*ULv*UHv)  # parent low -> leaf high
    K2=np.where(present&(np.abs((X-Y)/(2*S)-h)<=eps),(lam/2)/(2*eps*S/s),0)/(s*ULv*UHv)  # parent high -> leaf low
    lo,hi=(al+4*w)*s,(be-4*w)*s
    coreL=(L>=lo)&(L<=hi); coreH=(H>=lo)&(H<=hi)
    Rm=present&coreL[:,None]&coreH[None,:]&(np.abs(X-Y)<=2*(eps-2*w)*S)
    startmin=[float((K*s)[Rm].min()) for K in (KI,K1,K2)]
    want=[(a*cL,a*cH),(bl*cL,1-cH),(1-cL,bh*cH)]   # (row sums over high, column sums over low)
    worst_out=[]
    for K,(rw,cw) in zip((KI,K1,K2),want):
        oL=~coreL; oH=~coreH
        if REPLACE: K[oL,:]=0; K[:,oH]=0
        K[np.ix_(oL,oH)]=0
        for ix in np.nonzero(oL)[0]:
            P=np.nonzero((K[ix]>0)&coreH)[0] if not REPLACE else []
            if len(P)==0: P=np.nonzero(present[ix]&coreH)[0]; K[ix,P]+=(rw[ix]-K[ix].sum())/len(P)
            else: K[ix,P]+=(rw[ix]-K[ix].sum())/len(P)
        for iy in np.nonzero(oH)[0]:
            P=np.nonzero((K[:,iy]>0)&coreL)[0] if not REPLACE else []
            if len(P)==0: P=np.nonzero(present[:,iy]&coreL)[0]
            K[P,iy]+=(cw[iy]-K[:,iy].sum())/len(P)
        worst_out.append((len(np.nonzero(oL)[0]),len(np.nonzero(oH)[0])))
    cl=np.nonzero(coreL)[0]; ch=np.nonzero(coreH)[0]
    a_,b_=np.nonzero(Rm); ra=np.searchsorted(cl,a_); rb=np.searchsorted(ch,b_); rz=zz[a_,b_]
    nc,nd=len(cl),len(ch)
    def bins(idx,w_,n): return np.bincount(idx,weights=w_,minlength=n)
    def placesum(K): return np.bincount(zz[present],weights=K[present],minlength=nZ)
    out={}
    def solve(Ks,wants,ptarget):
        nsys=len(Ks); nv=nsys*(nc+nd)+nZ; A=[]; beta=np.zeros(nv); ps=np.zeros(nZ); idx=[]
        for o,(K,(rw,cw)) in enumerate(zip(Ks,wants)):
            off=o*(nc+nd)
            beta[off:off+nc]=(rw-K.sum(1))[cl]; beta[off+nc:off+nc+nd]=(cw-K.sum(0))[ch]; ps+=placesum(K)
            idx.append((off+ra,off+nc+rb,nsys*(nc+nd)+rz))
        beta[-nZ:]=ptarget-ps
        M_=np.zeros((nv,nv))
        for V in idx:
            for u in V:
                for v in V: np.add.at(M_,(u,v),1.0)
        M_/=s
        f=np.linalg.lstsq(M_,beta,rcond=1e-11)[0]
        res=np.abs(M_@f-beta).max()
        dg=np.diag(M_)
        if verbose: print('     zero-degree variables',int((dg==0).sum()),'with |beta|',np.abs(beta[dg==0]).max() if (dg==0).any() else 0,'; residual elsewhere',np.abs(M_@f-beta)[dg>0].max())
        for K,V in zip(Ks,idx):
            K[a_,b_]+=(f[V[0]]+f[V[1]]+f[V[2]])/s
        return np.abs(beta).max(),res,np.abs(f).max()
    bi=solve([KI],[want[0]],i)
    bl_=solve([K1,K2],[want[1],want[2]],1-i)
    sup=[K!=0 for K in (KI,K1,K2)]
    mins=[float((K*s)[Rm].min()) for K in (KI,K1,K2)]
    allmin=[float((K*s).min()) for K in (KI,K1,K2)]
    if verbose:
        print(f"s={s} eps={eps} eta={eta} seed={seed} e0={e0} h={h:.5f}: |L|={nL} |H|={nH} |Z|={nZ} m={m} n=({nl},{nh}) M={M} M/m={a:.3f} n/m={bl:.3f},{bh:.3f}")
        print(f"   sum eqs before steering {e_in/s**2:.2e},{e_lf/s**2:.2e} (/s^2) after {r_in/s**2:.1e},{r_lf/s**2:.1e}; tau1*s={t1*s:.3f} tau2*s={t2*s:.3f}; c range {min(cL.min(),cH.min()):.3f}..{max(cL.max(),cH.max()):.3f}; i {i.min():.3f}..{i.max():.3f}")
        print(f"   inner solve: |beta|={bi[0]:.3f} residual {bi[1]:.1e} |f|={bi[2]:.2f} ; leaf: |beta|={bl_[0]:.3f} residual {bl_[1]:.1e} |f|={bl_[2]:.2f}")
        out=[float(np.where(Rm,0,K*s).min()) for K in (KI,K1,K2)]
        print(f"   least entry outside the core pairs {np.round(out,3)}; negatives on core pairs {[int((K[Rm]<0).sum()) for K in (KI,K1,K2)]} of {int(Rm.sum())}")
        print(f"   min J*s on core start {np.round(startmin,3)} end {np.round(mins,3)}; min J*s anywhere {np.round(allmin,3)}; max J*s {max((K*s).max() for K in (KI,K1,K2)):.1f}")
    return min(allmin),bi,bl_
