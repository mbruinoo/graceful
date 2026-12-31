"""Referee A: cone law on whole numbers. Edge at place z: low floor(theta z), high z-low, theta uniform on [1/2-k,1/2+k]; exact interval lengths."""
import math
def law(N,lam):
    k=.4*lam; t0,t1=.5-k,.5+k
    D=math.log(t1/t0)/(2*k); a=(1+(2*lam-1)*(D-1))/(2*D)
    # per number m: total degree, leaf-ends, inner-leaf-ends (inner node with a leaf edge)
    tot=[0.]*(N+1); leaf=[0.]*(N+1); par=[0.]*(N+1)
    def I(lo,hi):  # int of p(theta) over [lo,hi] over 2k
        return ((a+.5)*(hi-lo)-(hi*hi-lo*lo)/2)/(2*k)
    for z in range(N):          # places 0..N-1 (lengths N..1)
        if z==0:
            cells=[(0,t0,t1)]
        else:
            cells=[(x,max(t0,x/z),min(t1,(x+1)/z)) for x in range(int(t0*z),min(z,int(t1*z))+1)]
        for x,lo,hi in cells:
            if hi<=lo: continue
            w=(hi-lo)/(2*k)
            P=I(lo,hi)                 # inner end low, leaf end high
            Q=I(1-hi,1-lo)             # inner end high, leaf end low
            R=(1-2*a)*w
            lowm=x; highm=N-(z-x)
            tot[lowm]+=w; tot[highm]+=w
            par[lowm]+=P; leaf[highm]+=P
            par[highm]+=Q; leaf[lowm]+=Q
    return k,D,a,tot,leaf,par
for lam in(.5,.3,.1,.02):
    N=4000
    k,D,a,tot,leaf,par=law(N,lam)
    def avg(u,v): 
        r=range(int(u*N),int(v*N)); n=len(r)
        d=sum(tot[m] for m in r)/n; lf=sum(leaf[m] for m in r)/n; pl=sum(par[m] for m in r)/n
        return d,lf,pl
    c=(1-lam)*(D-1)
    for u,v,name in((.02,.5-k-.01,'away'),(.5-.002,.5+.002,'centre'),(.5-k,.5+k,'middle window')):
        d,lf,pl=avg(u,v)
        print('lam %.2f %-13s degree %.4f (D %.4f)  leaves %.4f (1-c %.4f)  leaf edges leaving %.4f (lam(D-1) %.4f)  leaf-edge residual vs lam/(1-lam) per inner %.4f'%(lam,name,d,D,lf,1-c,pl,lam*(D-1),pl-lam/(1-lam)*(1-lf)))
    print('   middle window width 2k=%.3f ; global leaf edges share 2a=%.5f against lam=%.5f ; mean degree %.5f'%(2*k,2*a,lam,sum(tot)/(N+1)))
# signs on a fine grid of lambda
worst=(9,9,9)
for i in range(1,50001):
    lam=i/100000; k=.4*lam
    D=math.atanh(2*k)/k; a=(1+(2*lam-1)*(D-1))/(2*D)
    worst=(min(worst[0],(a-k)/lam),min(worst[1],1-2*a),min(worst[2],1-(1-lam)*(D-1)))
    assert D-2<=3*k*k+1e-9 and a<=lam/2+1e-12
print('grid: min (a-k)/lam %.4f, min 1-2a %.4f, min 1-c %.2e'%worst)
