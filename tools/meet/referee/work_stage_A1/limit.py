# same stage in the large-s limit: every number t present with weight U(t/s) (no sampling noise)
from build import dens,setup
import numpy as np
lam=.25
def run(s,eps,eta,steer=True,exch=True,verbose=True,e0=0.0,seed=1):
    k,h,mu=setup(eps); w=eps/20
    al=.5-eps-h; be=(1+k)*(.5+eps+h); ce=(al+be/(1+k))/2; half=(be/(1+k)-al)/2
    d=half-2*w; dp=half/4; hi_in=4*w*d/dp/(half/2)
    def q(t):
        v=t-ce
        return (1.0*((v>=-half)&(v<-half+4*w)) - 1.0*((v>half-4*w)&(v<=half))
                - hi_in*((v>=-half/2)&(v<0)) + hi_in*((v>=0)&(v<half/2)))
    t=np.arange(int(np.ceil(al*s)),int(be*s)+1); x=t/s
    cs,p,l=dens(x,eps,h,k,3000); Q=(q(x)-q(x/(1+k))) if exch else 0*x
    c=cs+eta*Q/2; U=cs+l+eta*Q
    rng=np.random.default_rng(seed)
    keep=(U>1e-9)&(rng.random(len(t))>=e0); t,x,c,U=t[keep],x[keep],c[keep],U[keep]
    Z=np.arange(int(s),int(np.ceil((1+k)*s))); Z=Z[rng.random(len(Z))>=e0]; z=Z.astype(float)
    n=len(t); nz=len(Z)
    X=t[:,None].astype(float); Y=t[None,:].astype(float); S=X+Y
    zi=-np.ones(int(4*s),int); zi[Z]=np.arange(len(Z)); zz=zi[t[:,None]+t[None,:]]; present=zz>=0
    W=U[:,None]*U[None,:]
    KI=np.where(present&(np.abs(Y-X)/(2*S)<=eps),(1-lam)/(2*eps*S/s),0)/s
    K1=np.where(present&(np.abs((Y-X)/(2*S)-h)<=eps),(lam/2)/(2*eps*S/s),0)/s
    K2=K1.T.copy()
    m=c.sum(); N=U.sum(); nn=N-m; M=nz-2*nn; a=M/m; b=nn/m
    cl=c.copy(); i=np.full(nz,1-lam); cl+=U*(m-cl.sum())/N; i+=(M-i.sum())/nz
    eq=lambda:(2*a*(cl@t)-i@z, 2*(b*(cl@t)+(U-cl)@t)-(1-i)@z)
    e_in,e_lf=eq(); t1=t2=0
    if steer:
        dt=t-(U@t)/N; dz=z-z.mean()
        t1=-(e_in+e_lf)/(2*(a+b-1)*((U*dt)@dt)); cl=cl+t1*U*dt
        t2=eq()[0]/(dz@dz); i=i+t2*dz
    core=(t>=(al+4*w)*s)&(t<=(be-4*w)*s)
    Rm=present&core[:,None]&core[None,:]&(np.abs(X-Y)<=2*(eps-2*w)*S)
    want=[(a*cl,a*cl),(b*cl,U-cl),(U-cl,b*cl)]
    start=[float((K*s)[Rm].min()) for K in (KI,K1,K2)]
    Ks=[KI,K1,K2]
    for K,(rw,cw) in zip(Ks,want):
        o=~core; K[np.ix_(o,o)]=0
        for ix in np.nonzero(o)[0]:
            P=np.nonzero((K[ix]>0)&core)[0]
            if len(P)==0: P=np.nonzero(present[ix]&core)[0]
            K[ix,P]+=(rw[ix]-K[ix].sum())*U[P]/U[P].sum()
        for iy in np.nonzero(o)[0]:
            P=np.nonzero((K[:,iy]>0)&core)[0]
            if len(P)==0: P=np.nonzero(present[:,iy]&core)[0]
            K[P,iy]+=(cw[iy]-K[:,iy].sum())*U[P]/U[P].sum()
    ci=np.nonzero(core)[0]; nc=len(ci); a_,b_=np.nonzero(Rm)
    ra=np.searchsorted(ci,a_); rb=np.searchsorted(ci,b_); rz=zz[a_,b_]; ww=W[a_,b_]
    res_=[]
    for sys_,ptar in (([0],i),([1,2],1-i)):
        ns=len(sys_); nv=ns*2*nc+nz; beta=np.zeros(nv); ps=np.zeros(nz); idx=[]; Mx=np.zeros((nv,nv))
        for o,j in enumerate(sys_):
            K=Ks[j]; rw,cw=want[j]; off=o*2*nc
            beta[off:off+nc]=(rw-K.sum(1))[ci]; beta[off+nc:off+2*nc]=(cw-K.sum(0))[ci]
            ps+=np.bincount(zz[present],weights=K[present],minlength=nz)
            idx.append((off+ra,off+nc+rb,ns*2*nc+rz))
        beta[-nz:]=ptar-ps
        for V in idx:
            for u in V:
                for v in V: np.add.at(Mx,(u,v),ww)
        Mx/=s
        f=np.linalg.lstsq(Mx,beta,rcond=1e-11)[0]
        res_.append((float(np.abs(beta).max()),float(np.abs(Mx@f-beta).max()),float(np.abs(f).max())))
        for j,V in zip(sys_,idx):
            Ks[j][a_,b_]+=ww*(f[V[0]]+f[V[1]]+f[V[2]])/s
    mins=[float((K*s)[Rm].min()) for K in Ks]
    out=[float(np.where(Rm,0,K*s).min()) for K in Ks]
    if verbose:
        print(f"s={s} eps={eps} eta={eta} h={h:.6f} exch={exch} steer={steer}: m={m:.1f} M/m={a:.3f} n/m={b:.3f}; sum eqs before {e_in/s**2:.1e},{e_lf/s**2:.1e}; c/U {(cl/U).min():.3f}..{(cl/U).max():.3f}; i {i.min():.3f}..{i.max():.3f}")
        print(f"   (beta,residual,|f|) inner {np.round(res_[0],4)} leaf {np.round(res_[1],4)}\n   least J*s: core start {np.round(start,2)} core end {np.round(mins,2)} outside core {np.round(out,2)}; negative core entries {[int((K[Rm]<0).sum()) for K in Ks]} of {int(Rm.sum())}")
