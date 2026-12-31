# Referee C: Lemma 1 (a)-(d) by quadrature; ranges of points 5 / 4.4 with exact (not first-order) units.
import numpy as np
def h_of(lam,eps):
    E=lambda f:np.mean(f((np.arange(20000)+.5)/10000*eps-eps))
    mu=E(lambda x:1/(1+2*x)); lo,hi=0,.25
    for _ in range(60):
        h=(lo+hi)/2
        if (1-lam)*mu+lam*E(lambda x:1/(1+2*h+2*x))>1: lo=h
        else: hi=h
    return h
def lemma1(lam,eps,eta):
    k=10*eps; om=eps/20; h=h_of(lam,eps); nz,nx=1200,1200
    z=1+k*(np.arange(nz)+.5)/nz; xi=eps*(2*(np.arange(nx)+.5)/nx-1)
    Z,X=np.meshgrid(z,xi,indexing='ij'); m=k/(nz*nx)
    al,be=.5-eps-h,(1+k)*(.5+eps+h); n=1400; g=np.linspace(al,be,n+1); t=(g[1:]+g[:-1])/2; dt=g[1]-g[0]
    H=lambda pos,w:np.histogram(pos.ravel(),g)[0]*m*w/dt
    c=H(Z*(.5+X),1-lam)          # 2c* per end /2: (low ends)/2 ; low ends density=(1-lam) -> 2c*
    c=c/2; p=H(Z*(.5-h-X),lam/2); l=H(Z*(.5+h+X),lam/2); U=c+l
    r=l.sum()/c.sum(); 
    tb=(U*t).sum()/U.sum(); V=((t-tb)**2*U).sum()*dt; Vz=k**3/12
    d=((r*c-p)*t).sum()*dt; t1=-d/((r+1)*V); t2=4*t1*V/Vz
    # bumps
    ov=be/(1+k); w4=4*om; ce=(al+ov)/2; q=np.zeros
    def q(x):
        o=np.zeros_like(x); D=(ov-al)/2-w4/2; Dp=.3*eps
        o[(x>=al)&(x<al+w4)]+=1; o[(x<=ov)&(x>ov-w4)]-=1
        o[abs(x-(ce-Dp))<w4/2]-=D/Dp; o[abs(x-(ce+Dp))<w4/2]+=D/Dp
        return o
    Q=q(t)-q(t/(1+k)); c1=c+eta*Q/2; U1=U+eta*Q; cc=c1+t1*U*(t-tb); i=1-lam+t2*(z-z.mean())
    e1=4*(cc*t).sum()*dt-(i*z).mean()*k; e2=2*((r*cc+U1-cc)*t).sum()*dt-((1-i)*z).mean()*k
    oz=(t<al+w4)|(t>be-w4*(1+k)); ex=lambda a,b:((a-b)[oz].min()/eta,(a-b)[oz].max()/eta)
    core=~oz
    print(f"lam={lam} eps={eps} eta={eta} h/eps={h/eps:.4f} r-lam/(1-lam)={r-lam/(1-lam):.1e} max tau1 term={abs(t1*(t-tb)).max():.1e} tau2 term={abs(t2*k/2):.1e}")
    pl=(t>al*(1)+2.4*eps)&(t<al+4.6*eps); print("  plateau U*: mean %.6f, single-bin noise %.1e"%(U[pl].mean(),U[pl].std()))
    print("  int Q, int tQ: %.1e %.1e; moment eqs residual/kappa^2: %.1e %.1e"%(Q.sum()*dt/k,(Q*t).sum()*dt/k,e1/k**2,e2/k**2))
    print("  outer excess/eta: inner %.2f..%.2f parent %.2f..%.2f leaf %.2f..%.2f"%(ex(2*cc,2*c)+ex(r*cc,p)+ex(U1-cc,l)), " min c,l in core %.3f %.3f; U1 range %.3f %.3f"%(c[core].min(),l[core].min(),U1.min(),U1.max()))
lemma1(.0625,.0005,.01); lemma1(.0625,.0002,.01)
def ranges(e):
    k=10*e;h=.02*e;om=e/20
    lo=lambda s:s*(.5-e-h+4*om); hi=lambda s:s*((1+k)*(.5+e+h)-4*om)
    F=(.5+4.1*e,.5+7*e); inf=9
    a=[]
    for z in np.linspace(1,1+5.1*e,400): a.append(min(z-F[0],hi(1/(1+k)))-max(z-F[1],lo(1/(1+k))))
    b=[min(z-F[0],hi(1))-max(z-F[1],lo(1)) for z in np.linspace(1+5.1*e,1+k,400)]
    F0=F[0]-(1+k)*(.5-e-h)
    g=.5+5.6*e+.5+4.5*e-(1+k)
    sw=[]
    for y in np.linspace(.5-e-h,.5+4.5*e,300):
        x=.5+5*e; z=x+y; y2=min(z*(.5+e-2*om),hi(1)); x2=z-y2
        sw.append((y2-y)/e if z<1+k and x2>0 else -9)
    print(f"eps={e}: kept/F overlap (in eps) prev {min(a)/e:.2f}, this {min(b)/e:.2f}; F above start of next stage {F0/e:.2f}; G beyond due {g/e:.2f}; least switch gain {min(sw):.2f}")
for e in (.01,.003,.001,.0001): ranges(e)
