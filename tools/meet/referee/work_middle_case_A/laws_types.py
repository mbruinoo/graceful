"""(2) of middle_case.md for the exchange types the page's program leaves out: I, and II with d <= 9 and d >= 10.
Laws of signed integer lengths straight from the moves of supplies_B.md section 3.2, on a fine grid. Referee A, from the text."""
import numpy as np
def run(typ,d,H,s0,nx,nl,fine=24):
    M=H-1; T=H*fine; t=(np.arange(T)+.5)/T; w=2*(1-t); w/=w.sum(); un=np.full(T,1/T)
    fl=lambda z:np.minimum(np.floor(H*z).astype(int),M)
    def law(L,p): a=np.bincount(L+H,p,2*H+1); return (a+a[::-1])/2
    mv={'U':(t,t/2),'b':(1-t,1-t/2),'V':(3*t/4,t/4)}
    def edge(m,r):                       # node goes old -> new, its neighbour stays on 1-old
        o,n=mv[m][::-1] if r else mv[m]; return law(fl(n)-fl(1-o),w)-law(fl(o)-fl(1-o),w)
    def cont(m,r):
        o,n=mv[m][::-1] if r else mv[m]; return law(fl(n),w)-law(fl(o),w)
    if typ=='I': X=[('V',0,d+1),('U',0,d+9)]; Lf=[('V',1,d+1),('U',1,d+9)]; kap=d*d+d-8
    elif d<=9: X=[('U',0,d+9),('b',1,9-d)]; Lf=[('U',1,d+9),('b',0,9-d)]; kap=d*d-5*d+18
    else: X=[('V',0,d-9),('V',1,d-9),('U',0,10*d)]; Lf=[('U',1,10*d)]; kap=2*d*d+12*d
    k=s0/kap                             # units of recipe altogether
    mx=k*sum(x[2] for x in X)/nx; ml=k*sum(x[2] for x in Lf)/nl; assert 8*mx<=1 and 8*ml<=1,(mx,ml)
    inner=law(fl(t)-fl(1-t),un); con=law(fl(t),un)
    a=np.arange(-M,M+1); tri=np.zeros(2*H+1); tri[a+H]=(H-np.abs(a))/H**2
    tot=s0*tri+nx*d*inner
    for m,r,c in X: tot=tot+k*c*d*edge(m,r)
    tot=tot+nl*(inner if typ=='I' else con)
    for m,r,c in Lf: tot=tot+k*c*(edge(m,r) if typ=='I' else cont(m,r))
    E=s0+nx*d+nl; fill=max(0,H-1-E); tot=tot+fill*inner; E+=fill; beta=E/H
    cs=np.concatenate([[0],np.cumsum(tot[1:2*H])]); up=lo=-9
    for l in range(1,2*H,1 if H<600 else 7):
        x=cs[l:]-cs[:-l]; up=max(up,(x-beta*l/2).max()); lo=max(lo,(beta*l/2-x).max())
    print(f'type {typ} d={d} H={H}: mass at x {mx:.3f}, leaf {ml:.3f}; over {up:.3f} (allowed 0.5), under {lo:.3f} (allowed 1.5)'); assert up<=.5+1e-3 and lo<=1.5+1e-3
run('I',3,500,1,90,120); run('I',12,1500,6,60,700); run('II',2,500,2,120,150); run('II',7,1000,4,80,300); run('II',15,2000,10,60,900); run('II',9,500,2,30,150)
