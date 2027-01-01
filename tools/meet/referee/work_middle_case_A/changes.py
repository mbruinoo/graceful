"""Section 4.3 and (6) of middle_case.md by simulation: pieces of 1 to 3 nodes at sites, F as hostile as item 3 allows, used lengths 1..wH.
Referee A. H = 2e7, delta = 0.02, 0.05; omega = delta/40 as the page demands at least."""
import numpy as np
rng=np.random.default_rng(1)
def run(H,dl,C,n,K=3):
    M=H-1; om=dl/40; R=int(np.ceil(om*H)); W=int(om*H)
    off=np.unique(np.concatenate([np.arange(C),(np.arange(0,int(dl*H/2))/dl).astype(np.int64)]))   # |F(r)| about delta r + C at each end
    F=np.zeros(H,bool); F[off[off<H//2]]=1; F[M-off[off<H//2]]=1
    F[H//3:2*H//3]=0                                                                    # Fact 1
    a=rng.integers(0,int(dl*R)+1,n); e0=rng.integers(0,R+1,n); z=rng.random(n); Z=np.minimum((H*z).astype(np.int64),M)
    lo,hi=H//3+1,2*H//3
    usedlen=lambda d:(d<=W)                       # also d = 0
    first=[]; now=[]; chg=[]
    for i in range(K):
        v=(Z if i%2==0 else M-Z)+rng.integers(0,R+1,n)-e0; first.append(v.copy())
        c=(v<0)|(v>M); c|=F[np.clip(v,0,M)]
        if i==0: c|=(v-a<=0)|usedlen(np.abs(v-a))
        else: c|=usedlen(np.abs(v-now[-1]))
        idx=np.flatnonzero(c)
        while len(idx):
            v[idx]=rng.integers(lo,hi,len(idx)); b=F[v[idx]]
            b|=usedlen(np.abs(v[idx]-(a[idx] if i==0 else now[-1][idx]))); idx=idx[b]
        now.append(v); chg.append(c)
    p=[c.mean() for c in chg]; assert max(p)<=5*dl
    sc=H/(K*n)                                    # scaled so that there are H nodes, H edges
    cells=200; grow=max((np.histogram(np.concatenate([v[c] for v,c in zip(now,chg)]),cells,(0,H))[0]).max()*sc*cells/H,0)
    def lens(x): return np.concatenate([np.where((x[0]>=0)&(x[0]<=M),x[0]-a,-1)]+[np.where((x[i]>=0)&(x[i]<=M)&(x[i-1]>=0)&(x[i-1]<=M),np.abs(x[i]-x[i-1]),-1) for i in range(1,K)])
    L0,L1=lens(first),lens(now); ch=np.concatenate([chg[0]]+[chg[i]|chg[i-1] for i in range(1,K)])
    gl=np.histogram(L1[ch],cells,(0,H))[0].max()*sc*cells/H
    assert grow<=40*dl and gl<=80*dl
    worst=0
    for r in (R//4,R,4*R,H//100,H//20,H//5):
        lost=((L0>M-r)&ch).sum()*sc; worst=max(worst,lost/(8*dl*r+8*C+72*om*H)); load=(L1>M-r).sum()*sc
        assert load>=r*(1-5*dl)-R-(8*dl*r+8*C+72*om*H)-5*np.sqrt(r*sc)
    print(f'H={H} delta={dl}: nodes changed {[round(x/dl,2) for x in p]} delta (allowed 5); growth of a number {grow/dl:.2f} delta (40), of a length {gl/dl:.2f} delta (80); loss of long lengths at most {worst:.3f} of the bound')
run(2*10**7,.02,40,6*10**6); run(2*10**7,.05,40,6*10**6)
