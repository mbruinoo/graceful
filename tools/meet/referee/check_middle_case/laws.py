"""Section 4: the sum of the laws of all lengths after exchange, rounding, shifts and site numbers, computed from the moves
(type III, leaf and path windows), against the stated bounds; and the change of window weights in small exact cases."""
import numpy as np, random
from fractions import Fraction as F
def run(H,R,s0,nx,d,nl,afrac,fine=40):
    M=H-1; T=H*fine; t=(np.arange(T)+.5)/T
    pt=2*(1-t); pt/=pt.sum(); fl=lambda z:np.minimum((H*z).astype(int),M)
    def signed(W,p):   # both signs, half weight, index W+H
        a=np.bincount(W+H,p,2*H+1); return (a+a[::-1])/2
    un=np.full(T,1/T); inner=signed(2*fl(t)-M,un)
    def edge(old,new): return signed(fl(new)+fl(old)-M,pt)-signed(2*fl(old)-M,pt)
    def cont(old,new): return signed(fl(new),pt)-signed(fl(old),pt)
    u,v=1-t,1-t/2; a,b=3*t/4,t/4          # U-bar, V
    mu=s0*10/(2*d)/nx                     # mass at each x (kappa = 2d for mass 10)
    k=mu/10*nx
    tot=np.zeros(2*H+1)
    diff=np.bincount((np.abs(np.arange(-M,M+1))),H-np.abs(np.arange(-M,M+1)),H)/H**2
    win=np.zeros(2*H+1); win[H:2*H]=diff/2; win+=win[::-1]
    tot+=s0*win
    tot+=nx*d*inner+k*10*d*edge(u,v)      # edges of x, U-bar first
    tot+=nl*inner+k*((d+10)*(edge(a,b)+edge(b,a))+10*edge(v,u))
    contacts=nx*signed(fl(t),un)+k*10*cont(u,v)
    fill=H-1-(s0+nx*d+nl+nx); assert fill>=0
    tot+=fill*inner; E=s0+nx*d+nl+nx+fill; beta=E/H
    allm=tot+contacts
    cs=np.concatenate([[0],np.cumsum(allm[1:2*H])])    # integers -M..M
    worst=0
    for l in (1,2,3,R+1,7*R,H): 
        x=cs[l:]-cs[:-l]; worst=max(worst,(x-beta*l/2).max()-.5,(beta*l/2-x).max()-1.5)
    assert worst<1e-6,worst
    ker=np.convolve(np.ones(R+1),np.ones(R+1))/(R+1)**2     # e_v-e_u, from -R
    f=np.convolve(tot,ker)                                  # index j+H+R
    law=lambda f,j:f[j+H+R]+f[-j+H+R]
    j=np.arange(1,M+1); L=law(f,j)
    # contacts with their real sign, each at site number a
    c=np.zeros(2*H+1); c[H:]=2*contacts[H:]; c[H]=contacts[H]; fc=np.convolve(c,ker)
    amax=max(1,int(afrac*R)); Lc=sum(np.where(j+aa<=M+R,fc[np.minimum(j+aa+H+R,len(fc)-1)],0) for aa in range(amax+1))/(amax+1)
    tot_=L+Lc; up=(tot_-beta).max(); lo=(beta-tot_[(j>R)&(j<=M-R)]).max()
    dl=2*amax/(R+1)
    assert up<=1/(R+1)+dl+1e-9 and lo<=3/(R+1)+dl+1e-9,(up,lo)
    print(f'H={H} R={R}: mass at x {mu:.3f}; intervals within the bound; a length is over by at most {up:.4f} (bound {1/(R+1)+dl:.4f}), short by {lo:.4f} (bound {3/(R+1)+dl:.4f})')
run(4000,40,5,240,2,700,.1); run(4000,100,3,60,7,500,.05); run(8000,64,14,500,3,1500,.2)
def windows(H,R,m0,seed):
    """leaf window, exact: conditional masses, multiplier, kept laws"""
    rnd=random.Random(seed); M=H-1
    for e0 in range(-(-R//4),3*R//4+1):
        q=[F(sum(0<=z-ev+e0<=M for ev in range(R+1)),(R+1)*H) for z in range(H)]
        assert min(q)>=F(1,4*H)
        rows=[(a,x) for a in range(1,H) for x in range(1,H) if x!=a]; nu={r:F(1,50*H) for r in rnd.sample(rows,H)}
        mu=sum(nu.values()); pA=[sum(v for (a,x),v in nu.items() if a==y) for y in range(H)]
        phi=F(1,2); new={}
        for a in range(H):
            for x in range(H):
                new[a,x]=q[a]*q[x]-nu.get((a,x),0)/(phi*m0)
        for a in range(H): assert sum(new[a,x] for x in range(H))+pA[a]/(phi*m0)==q[a]*sum(q)
    return True
assert all(windows(12,5,10**3,s) for s in range(3)); print('windows: conditional mass at least 1/(4H); parent keeps its law exactly')
