"""Sections 2.2, 2.3 (Lemmas 3 and 4): the ideal laws as numbers, all numbers present, eps finite.  Built from the text: growing law with shift h, exchange eta*q, two slopes, outer zones by hand, smallest correction F+G+g on the core.
kind 'O': ordinary stage, places [s,(1+10eps)s).  kind 'M': last stage near its lower end: constant width from (1+10eps)s on, block core u<=8.5, v<16.
Prints the least value on the core of (kernel after)/(kernel before), and the largest error left in any wanted sum.
Expected before the run: positive, about 0.5 to 0.9 for eps=0.001; worse for larger eps and small lambda; error left ~ 1e-6 or less (grid)."""
import numpy as np
def run(kind,lam,eps,eta,es=24):
    s=round(es/eps);K=10*eps;sp=int(np.ceil((1+K)*s-1e-9));om=eps/20
    xi=eps*((np.arange(40000)+.5)/20000-1);mu=(1/(1+2*xi)).mean();a,b=0,.25
    for _ in range(60):
        h=(a+b)/2;a,b=(h,b) if (1-lam)*mu+lam*(1/(1+2*h+2*xi)).mean()>1 else (a,h)
    u0=-1-h/eps-3/es;u1=7.2 if kind=='O' else 13.0
    t0=int(np.floor(s*(.5+eps*u0)));t=np.arange(t0,int(s*(.5+eps*u1))+1);n=len(t);u=(t/s-.5)/eps
    X,Y=np.meshgrid(t,t,indexing='ij');Z=X+Y
    def cell(o,W): return np.clip(np.minimum(o+.5,W)-np.maximum(o-.5,-W),0,None)/(2*W)     # share of offsets in a cell
    def kern(sign,z_ok,grow):
        W=np.where(grow,eps*Z,eps*sp);H=np.where(grow,h*Z,0);return cell(X-Z/2-sign*H,W)*z_ok   # X end is at z/2+sign*h*z+xi
    ok=(Z>=s)&(Z<sp) if kind=='O' else Z>=s
    gr=Z<sp;I=(1-lam)*kern(0,ok,gr);A=lam/2*kern(-1,ok,gr);B=lam/2*kern(1,ok,gr)            # A: parent X (low), leaf Y;  B: leaf X (low), parent Y
    cs=I.sum(1)/2;ps=A.sum(1);ls=B.sum(1);r=lam/(1-lam)
    bump=lambda a_,b_:((u>=a_)&(u<b_)).astype(float)
    def q(lo,hi):                                                                         # four bumps on [lo,hi], integral 0, moment 0
        m=(lo+hi)/2;w=.2;o1=bump(lo,lo+w);o2=bump(hi-w,hi);i1=bump(m-.5,m-.1);i2=bump(m+.1,m+.5);o=o1/o1.sum()-o2/o2.sum();i=i1/i1.sum()-i2/i2.sum()
        return (o-i*(o*t).sum()/(i*t).sum())*o1.sum()
    e0=1+h/eps
    if kind=='O': Qx=q(-e0,e0)-q(5-e0*(1+K),5+e0*(1+K));wantN=cs+ls+eta*Qx
    else:
        Zg=np.arange(s,int(s*(1+34*eps)));f=np.zeros(n)
        for z in Zg: f+=(1-lam)/2*cell(t-z/2,eps*z)+lam/2*cell(t-z/2-h*z,eps*z)
        Qx=q(-e0,e0);wantN=f+eta*Qx
    lo=(.5-eps-h)+4*om;hi=(1+K)*(.5+eps+h)-4*om if kind=='O' else .5+eps*8.5
    co=(t>=lo*s)&(t<=hi*s);V=(co|(kind=='O'))*(cs+ls);zz=np.arange(s,sp if kind=='O' else int(s*(1+16*eps)));iz=zz-zz.mean()
    if kind=='M':                                                                          # equal counts on the grid
        d=(cs+ls-wantN)[u<=8.5].sum();wantN=wantN+d*np.where(u<=8.5,V,0)/V[u<=8.5].sum();wantN[u>8.5]=(cs+ls)[u>8.5]
    sl=V*(t-(V*t).sum()/V.sum())
    def beta(t1,t2):
        c=cs+eta*Qx/2+t1*sl;c=c+(cs.sum()-c.sum())*V/V.sum();return 2*c-I.sum(1),r*c-ps,wantN-c-ls,t2*iz
    def mom(t1,t2):
        a_,b_,c_,g=beta(t1,t2);return np.array([2*(a_*t).sum()-(g*zz).sum(),2*((b_+c_)*t).sum()+(g*zz).sum()])
    m0=mom(0,0);M=np.column_stack([mom(1e-3,0)-m0,mom(0,1e-3)-m0])/1e-3;t1,t2=np.linalg.solve(M,-m0);bI,bP,bL,g=beta(t1,t2)
    I2,A2,B2=I.copy(),A.copy(),B.copy()
    def add(x,yl,yh):
        y=np.nonzero((u>=yl)&(u<=yh))[0];k=len(y)
        I2[x,y]+=bI[x]/k;I2[y,x]+=bI[x]/k;A2[x,y]+=bP[x]/k;B2[y,x]+=bP[x]/k;B2[x,y]+=bL[x]/k;A2[y,x]+=bL[x]/k
    out=np.nonzero(~co&((cs+ls>0)|(np.abs(Qx)>0)))[0];neg=0
    for x in out:
        if kind=='M' and u[x]>8: continue
        neg=min(neg,bI[x],bP[x],bL[x]);add(x,*((1.2,4) if u[x]<2 else (-.7,3)))
    C=co[X-t0]&co[Y-t0]&ok&(np.abs(X-Y)<=2*(eps-2*om)*np.minimum(Z,sp))&(Z<=zz[-1]);i,j=np.nonzero(C);k=t[i]+t[j]-zz[0];nz=len(zz)
    inz=lambda KK:np.bincount((Z[ok&(Z<=zz[-1])]-zz[0]),KK[ok&(Z<=zz[-1])],nz)
    def solve(rows,cols,dims,rhs):
        o=np.cumsum([0]+dims);idx=[[o[q_]+v for q_,v in blk] for blk in rows];S=np.zeros((o[-1],)*2)
        for blk in idx:
            for p in blk:
                for q_ in blk: np.add.at(S,(p,q_),1.)
        has=np.diag(S)>0;ph=np.zeros(o[-1]);ph[has]=np.linalg.lstsq(S[np.ix_(has,has)],rhs[has],rcond=1e-11)[0]
        return [sum(ph[p] for p in blk) for blk in idx],np.abs(S@ph-rhs)[has].max()
    c=cs+eta*Qx/2+t1*sl;c=c+(cs.sum()-c.sum())*V/V.sum()
    f=lambda w,KK,ax:np.where(co,w-KK.sum(ax),0)
    (d,),r1=solve([[(0,i),(1,j),(2,k)]],0,[n,n,nz],np.concatenate([f(2*c,I2,1),f(2*c,I2,0),(1-lam)+g-inz(I2)]))
    (dA,dB),r2=solve([[(0,i),(1,j),(4,k)],[(2,i),(3,j),(4,k)]],0,[n,n,n,n,nz],np.concatenate([f(r*c,A2,1),f(wantN-c,A2,0),f(wantN-c,B2,1),f(r*c,B2,0),lam-g-inz(A2+B2)]))
    rat=[(1+dd/KK[i,j])[KK[i,j]>.5*KK[C].max()].min() for dd,KK in((d,I2),(dA,A2),(dB,B2))]
    return h/eps**2,neg,max(r1,r2),rat
if __name__=='__main__':
    for kind in 'OM':
        for eps in(.005,.001,.0003):
            for lam in(1/16,.25):
                for eta in(lam/60,lam/10):
                    h,neg,res,rat=run(kind,lam,eps,eta);print('%s eps=%.4f lambda=%.3f eta=%.4f: h/eps^2=%.2f  smallest addition at an outer number %+.1e  error left %.0e  least kernel after/before: inner %.2f, leaf %.2f %.2f'%((kind,eps,lam,eta,h,neg,res)+tuple(rat)),flush=True)
