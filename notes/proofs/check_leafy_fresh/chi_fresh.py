"""Fresh reader: the coins of 8.2/8.3 on real random sets, last stage reduced to numbers 0..n-1 (all with label >= j).
Sums (R) for numbers and lengths, slots (S1), with and without the factor chi. Also |Y_R| against S_R."""
import numpy as np
rng=np.random.default_rng(3)
def one(n,tau,t1,chi_on):
    H=(n-1)//2; x=np.arange(n); g=np.minimum(x,H)+np.minimum(n-1-x,H); l=np.arange(n); G=2*(n-l)
    YR=rng.random(n)<tau*g/n; D=(rng.random(n)<tau*G/n)&(l>=1)&(l<=H); Y1=~YR&(rng.random(n)<t1); X=~YR&~Y1
    a=tau*g/n/(np.where(chi_on,(1-tau*g/n)*(1-t1),1))*X
    # w=n^2/(tau^2 g g G)
    Dn=np.where(D,1/G.astype(float),0); Dn=np.r_[Dn[:0:-1],Dn]   # index d+n-1
    f=lambda v:np.convolve(v,Dn)[n-1:2*n-1]
    num=(n*n/tau**2)*f(a/g)/g; slot=(n*n/tau**2)*f(YR/g)/g
    c=np.correlate(a/g,YR/g,'full'); mid=n-1; L=np.arange(1,H+1)
    ln=(n*n/tau**2)*(c[mid+L]+c[mid-L])/G[L]
    return num.mean(),num.std(),slot.mean(),slot.std(),ln.mean(),ln.std(),a.sum()/YR.sum()
for tau,t1 in ((.2,.05),(.1,.02)):
  for on in (True,False):
    r=np.mean([one(6000,tau,t1,on) for _ in range(12)],0)
    print("tau",tau,"tau1",t1,"chi",on,"number %.3f+-%.3f slot %.3f+-%.3f length %.3f+-%.3f  S_R/|Y_R| %.3f"%tuple(r))
# (8.3): parity on random trees, random partial placements (numbers a random bijection: only sums are used when lengths are 1..N,
# so test on graceful labellings of caterpillars) : remove leaves A from a graceful tree
import random
random.seed(1)
def cat(leaves):   # classical graceful labelling of a caterpillar with given numbers of leaves on the spine
    N=len(leaves)-1+sum(leaves); lo,hi=0,N; lab=[];E=[];side=0;cur=0;lo=1
    for i,k in enumerate(leaves):
        lab.append(cur)
        for _ in range(k+(i<len(leaves)-1)):
            if side==0: y=hi;hi-=1
            else: y=lo;lo+=1
            E.append((cur,y)); last=y
        cur=last; side^=1
    return N,E
bad=0
for _ in range(400):
    N,E=cat([random.randrange(4) for _ in range(random.randrange(2,30))])
    assert sorted(abs(a-b) for a,b in E)==list(range(1,N+1))
    deg={}
    for a,b in E: deg[a]=deg.get(a,0)+1;deg[b]=deg.get(b,0)+1
    lv=[(a if deg[b]==1 else b,b if deg[b]==1 else a) for a,b in E if min(deg[a],deg[b])==1 and max(deg[a],deg[b])>1]
    A=[q for q in lv if random.random()<.5]; ys={y for _,y in A}
    left=sum(p for p,_ in A)+sum(ys)+sum(abs(p-y) for p,y in A)
    right=sum((1+d)*v for v,d in deg.items() if v not in ys)
    bad+=(left-right)%2
print("(8.3) failures",bad,"of 400")
