"""Referee A: the plan of EXPONENT_DOWN.md, section 2, written from the text.  python3 mech.py [theta]  (prints only)"""
import numpy as np, sys
def model(R,w,M=3000):
    r=R-1; t=np.linspace(0,w,M+1); Y=np.zeros(M+1); h=t[1]
    F=lambda s,y:-2*(.5+r*(1-s/w)+r*y)/(1-2*s)
    for i in range(M,0,-1):
        k=F(t[i],Y[i]); Y[i-1]=Y[i]-h*F(t[i]-h/2,Y[i]-h/2*k)
    vm=1/(1+r+r*Y[0]); return vm,t,vm*(1+r*(1-t/w)+r*Y)
def pairing(R,w,K=200000):
    vm,te,ve_=model(R,w)
    x=(np.arange(K)+.5)/K
    v=np.where(x<w,np.interp(x,te,ve_),np.where(x>1-w,np.interp(1-x,te,ve_),vm))
    Vc=np.concatenate([[0],np.cumsum(v)/K]); tot=Vc[-1]; g=np.linspace(0,1,K+1); V=lambda s:np.interp(s,g,Vc)/tot
    s=(np.arange(K)+.5)/K*(1-w); wt=vm/2*(1-w)/K/tot
    e=(np.arange(K//4)+.5)/(K//4)*w; we=(np.interp(e,te,ve_)-vm/2)*w/(K//4)/tot
    a=np.concatenate([V(s),V(s+w),V(e),V(1-e)]); b=np.concatenate([V(s+w),V(s),V(1-e),V(e)])
    W=np.concatenate([np.full(K,wt),np.full(K,wt),we,we])
    return a,b,W,(g,Vc/tot)
class Lane:
    def __init__(L,N,x,R,w,rnd,theta,solo=False):
        pieces=[]
        for p in range(N):
            col=np.where(rnd.random(x)<.7,1,-1); hubs=rnd.choice(x,2,replace=False)
            light=(R-1)*x*rnd.uniform(.75,1.4); split=rnd.uniform(.2,.8); hl=[]
            for h,f in zip(hubs,(split,1-split)):
                m,nu=(3,-1) if rnd.random()<.4 else (1,1); hl.append((h,m,nu,light*f/m))
            pieces.append((col,hl))
        V=np.array([[sum(h[3] for h in hl),sum(h[3]*h[1] for h in hl),sum(h[3]*h[2] for h in hl)] for _,hl in pieces]); V=(V-V.mean(0))/(np.abs(V).max(0)+1e-9)
        free=np.ones(N,bool); s=np.zeros(3); order=[]
        for k in range(N):
            c=np.where(free)[0]; j=c[np.argmin(((s+V[c])**2).sum(1))]; order.append(j); free[j]=0; s+=V[j]
        acc=np.zeros(5); col_all=[]; hub=[]; hc=[]; c=[]; m=[]; nu=[]
        for idx,p in enumerate(order):
            col,hl=pieces[p]
            def vec(o):
                v=np.zeros(5); v[0]=o*col[0]; v[1]=o*col.sum()/x
                for h,mm,nn,cc in hl: v[2:]+=o*col[h]*np.array([cc,cc*mm,cc*nn])/(R*x)
                return v
            o=1 if ((acc+vec(1))**2).sum()<=((acc+vec(-1))**2).sum() else -1; acc+=vec(o)
            for h,mm,nn,cc in sorted(hl):
                hub.append(idx*x+h); hc.append(1 if o*col[h]>0 else 0); c.append(cc); m.append(mm); nu.append(nn)
            col_all+=list(o*col)
        L.s=np.array(col_all,float); L.S=len(col_all); L.hub=np.array(hub); L.hc=np.array(hc); L.c=np.array(c,float); L.m=np.array(m,float); L.nu=np.array(nu,float)
        L.n=L.S+(L.c*L.m).sum(); L.R=L.n/L.S; L.N=N; L.w=w; L.solo=solo; L.rho=np.zeros(L.S); L.z=None
        if solo:
            L.a=L.b=L.A=L.B=np.zeros(0,int); L.x=np.zeros(0); L.ell=L.c.copy(); L.hs=L.hub.copy(); return
        a,b,W,(g,Vc)=pairing(L.R,w)
        lo=np.where(L.hc==0)[0]; hi=np.where(L.hc==1)[0]; Cl=L.c[lo].sum(); Ch=L.c[hi].sum()
        ia=lo[np.minimum(np.searchsorted(np.cumsum(L.c[lo])/Cl,a),len(lo)-1)]; ib=hi[np.minimum(np.searchsorted(np.cumsum(L.c[hi])/Ch,b),len(hi)-1)]
        u,inv=np.unique(ia*len(L.c)+ib,return_inverse=True); q=np.bincount(inv,W); pa,pb=u//len(L.c),u%len(L.c)
        A=np.minimum(L.hub[pa],L.hub[pb]); B=np.maximum(L.hub[pa],L.hub[pb]); ok=B>A
        L.a,L.b,L.A,L.B=pa[ok],pb[ok],A[ok],B[ok]; L.x=(1-2*theta)*min(Cl,Ch)*q[ok]/q.sum(); L.ell=2*theta*L.c
        K=2*x; L.hs=np.where(L.hub>=L.S-K,L.S-K,L.hub)          # last two pieces' worth share one end box
        L.z0=np.diff(np.interp(np.arange(L.S+1)/L.S,Vc,g))*L.n   # model duration of each step
    def fill(L):
        S=L.S; A=np.r_[L.A,L.hs]; B=np.r_[L.B,np.full(len(L.hs),S)]; W=np.r_[L.x*(L.m[L.a]+L.m[L.b]),L.ell*L.m]; g=1+L.rho
        z=L.z if L.z is not None else (np.ones(S)*L.n/S if L.solo else L.z0)
        for it in range(8000):
            Z=np.r_[0,np.cumsum(z)]; r=W/(Z[B]-Z[A]); y=g+z*cov(S,A,B,r); e=np.abs(y/z-1).max(); z=y
            if e<1e-9: break
        L.z=z
def cov(S,A,B,q): return np.cumsum(np.bincount(A,q,S+1)-np.bincount(B,q,S+1))[:S]
def run(lanes,cu,rounds=60):
    u=1.; n=1+cu+sum(L.n for L in lanes)
    for k in range(rounds):
        for L in lanes:
            L.fill(); Z=np.r_[0,np.cumsum(L.z)]; L.beta=Z[-1]/(n-u); L.T=u+(n-u)*Z/Z[-1]
            L.kap=2*L.x/(L.T[L.B]-L.T[L.A]); L.ks=L.ell/(n-L.T[L.hs])
        y=np.unique(np.concatenate([L.T for L in lanes])); mid=(y[1:]+y[:-1])/2; dy=np.diff(y)
        num=0.; Bq=np.full(len(mid),1-cu/(n-u)); sg=0.; obar=0.
        for L in lanes:
            S=L.S; i=np.clip(np.searchsorted(L.T,mid)-1,0,S-1); L.i=i; a,b=L.a,L.b
            L.own=L.beta*(1+L.rho)/L.z
            L.gm=cov(S,L.A,L.B,L.kap*(L.m[a]-L.m[b])/2); gv=cov(S,L.A,L.B,L.kap*(L.nu[a]-L.nu[b])/2)
            vb=cov(S,L.A,L.B,L.kap*(L.nu[a]+L.nu[b])/2)+cov(S,L.hs,np.full(len(L.hs),S),L.ks*L.nu)
            num=num+L.s[i]*L.own[i]+gv[i]; Bq=Bq-vb[i]; sg=sg+L.s[i]*L.gm[i]; obar=obar+L.own[i]
        d=num/(Bq+sg); D=np.r_[-u,-u+np.cumsum(d*dy)]; ch=0
        for L in lanes:
            if L.solo: continue
            DT=np.interp(L.T,y,D); r=np.bincount(L.i,d*L.gm[L.i]*dy,L.S)
            dd=L.x*(DT[L.B]-DT[L.A])/(L.T[L.B]-L.T[L.A]); e=L.c-np.bincount(L.a,L.x+dd,len(L.c))-np.bincount(L.b,L.x-dd,len(L.c))
            ch=max(ch,np.abs(e-L.ell).max(),np.abs(r-L.rho).max()); L.ell=(L.ell+e)/2; L.rho=(L.rho+r)/2
        if ch<1e-6: break
    return dict(n=n,u=u,y=y,D=D,d=d,B=Bq,obar=obar,ch=ch,k=k)
def check(lanes,cu,p,grid=800):
    n,u,y,D=p['n'],p['u'],p['y'],p['D']; P=(y-D)/2; Q=(y+D)/2; K=np.linspace(0,n,grid)
    Pt=lambda t:np.interp(t,y,P); Qt=lambda t:np.interp(t,y,Q); PK,QK=Pt(K),Qt(K); s=np.zeros(grid); t=np.zeros(grid)
    def solo(h,k,low):
        U,V,VK=(Pt,Qt,QK) if low else (Qt,Pt,PK)
        return k*(np.clip(K-U(h),V(h),V(n))-V(h)+U(n)-np.clip(n+U(h)-K,U(h),U(n)))
    lc=cu/(n-u); s+=solo(u,lc,True); t+=lc*np.clip(K-u,0,None); stepmax=0; give=0
    for L in lanes:
        for lo in range(0,len(L.a),500):
            c=slice(lo,lo+500); A=L.T[L.A[c]][:,None]; B=L.T[L.B[c]][:,None]; k=L.kap[c][:,None]; ha=L.T[L.hub[L.a[c]]][:,None]; hb=L.T[L.hub[L.b[c]]][:,None]
            t+=(k*(np.clip(QK,Qt(A),Qt(B))-Qt(A)+np.clip(PK,Pt(A),Pt(B))-Pt(A))).sum(0)
            s+=(k*(np.clip(K-Pt(ha),Qt(A),Qt(B))-Qt(A)+np.clip(K-Qt(hb),Pt(A),Pt(B))-Pt(A))).sum(0)
        for h,hs,c,k in zip(L.T[L.hub],L.T[L.hs],L.hc,L.ks):
            if h!=hs: give+=k*(n-hs); continue
            t+=k*np.clip(K-h,0,None); s+=solo(h,k,c==0)
        own=np.bincount(L.i,(L.own[L.i]-p['d']*L.gm[L.i])*np.diff(y),L.S); stepmax=max(stepmax,np.abs(own-1).max())
    return np.abs(s-t).max(), t[-1], stepmax, give
CASES={"a":("R=2",[(500,8,2)],(3,100,3)),"b":("R=2, 4x pieces",[(2000,8,2)],(3,400,3)),"c":("R=3",[(1500,6,3)],(3,150,3)),"d":("two lanes R=2,3",[(600,8,2),(1200,4,3)],(3,200,2)),"e":("R=2 and a leafless lane",[(800,6,2),(800,5,1)],(3,100,3))}
if __name__=="__main__":
    theta=float(sys.argv[1]) if len(sys.argv)>1 else .08
    for key in (sys.argv[2] if len(sys.argv)>2 else "abcde"):
        name,spec,few=CASES[key]; rnd=np.random.default_rng(1); w=1/(8*max(s[2] for s in spec))
        lanes=[Lane(N,x,R,w,rnd,theta) for N,x,R in spec]+[Lane(*few,w,rnd,theta,True)]
        cu=int(sum(L.n for L in lanes)*.1); p=run(lanes,cu); law,tot,sm,give=check(lanes,cu,p); n=p['n']; D=p['D'][1:]
        print(f"{name}: n={n:.0f} rounds {p['k']+1} change {p['ch']:.1e}; sum of rates {sum(L.beta for L in lanes)+cu/(n-1):.6f}; |D'| max {np.abs(p['d']).max():.3f}; D range/n {(D.max()-D.min())/n:.5f}; min B {p['B'].min():.3f}, min own speed {p['obar'].min():.3f}, var B {np.abs(np.diff(p['B'])).sum():.2f}; step count off 1 by {sm:.1e}; slot-tag {law:.2e} of {tot:.0f} (given up {give:.0f})",flush=True)
        for L in lanes:
            if L.solo: continue
            z=L.z*(L.n/L.z.sum()); x=z/L.z0
            print(f"    R={L.R:.2f} N={L.N}: z/z0 in [{x.min():.2f},{x.max():.2f}], sum|z-z0|/n {np.abs(z-L.z0).sum()/L.n:.4f}, max|rho| {np.abs(L.rho).max():.3f} (R/(Nw) {L.R/(L.N*L.w):.3f}), ell/c in [{(L.ell/L.c).min():.3f},{(L.ell/L.c).max():.3f}]",flush=True)
