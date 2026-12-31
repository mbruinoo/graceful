"""Controls: (a) pair boxes with a hub counted at the wrong end; (b) no even order and no signs; (c) which term grows in scale.py;
(d) Lemma 2's inequality, (e) order and sign lemmas on random vectors."""
import numpy as np
from run2 import *
from half_c import fill,order_lemma,sign_lemma
L=list(fam())
for k in (0,1):
    n,p,kw=L[k]
    for o in ({},dict(same_end=True),dict(evenrow=False)):
        i=build(p,w=.1,**kw,**o); print(n,o,{x:(round(float(i[x]),3) if not isinstance(i[x],str) else i[x]) for x in ('noplan','lawgap','err','contacts','Urow','D') if x in i})
for N in (160,320,480):
    t=T(); [cater(t,0,5,lambda j:6 if j%2 else 0) for _ in range(N)]
    i=build(t.p,X=60,h=7,w=.1); print(N,{x:i[x] for x in ('err','given','open','contacts','Urow','bound')},'(10): %.3f N'%(i['(10) pieces']/N))
rng=np.random.default_rng(1); worst=1e9;res=0
for _ in range(300):
    S=int(rng.integers(3,40));B=int(rng.integers(1,30));lo=rng.integers(0,S,B);hi=np.array([rng.integers(l+1,S+1) for l in lo])
    W=rng.exponential(3,B);g=rng.uniform(.5,1.5,S);z,r,_=fill(S,lo,hi,W,g); res=max(res,np.abs(g+z*r-z).max(),abs(z.sum()-g.sum()-W.sum()))
    z0=z*np.exp(rng.normal(0,1,S));c=np.concatenate([[0],np.cumsum(z0)]);Z=c[hi]-c[lo];d=g/z0-1+np.array([(W/Z)[(lo<=i)&(hi>i)].sum() for i in range(S)])
    q=z/z0; worst=min(worst,(d*(z-z0)).sum()-(g*(q-1-np.log(q))).sum())
print('Lemma 2: residual %.1e, least slack of the inequality %.3g'%(res,worst))
a=b=0
for _ in range(20):
    V=rng.uniform(0,1,(80,3))**rng.integers(1,6);V-=V.mean(0);a=max(a,np.abs(np.cumsum(V[order_lemma(V)],0)).max())
    V=rng.uniform(-1,1,(200,5));b=max(b,np.abs(np.cumsum(V*sign_lemma(V)[:,None],0)).max())
print('Lemma 3: %.2f (bound 3); Lemma 4: %.2f (bound 10)'%(a,b))
