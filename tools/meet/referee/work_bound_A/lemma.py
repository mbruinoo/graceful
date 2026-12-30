# attack |eta|^2 <= 4k Delta on the cell: eta' = distance to nearest lift of H, projected on W
import numpy as np
rng=np.random.default_rng(int(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 1)
def Delta(a,b,d):
    k=len(a); A=np.abs(np.fft.fft(np.exp(2j*np.pi*a))/k)**2; B=np.abs(np.fft.fft(np.exp(2j*np.pi*b))/k)**2
    c=B.copy()
    if d==2: c=np.real(np.fft.ifft(np.fft.fft(B)**2))
    idx=(-np.arange(k))%k
    return 1-float(A@c[idx])
def Delta_brute(a,b,d):
    k=len(a); y=np.arange(k); tot=0
    for z in np.ndindex(*(k,)*d):
        ph=a.copy()
        for zi in z: ph=ph+b[(y-zi)%k]
        tot+=abs(np.exp(2j*np.pi*ph).mean())**2
    return 1-tot/k**d
def dist2(a,b,d):
    # min over theta' in H of |eta - zeta_W|^2, zeta nearest lift (an upper bound for |eta|^2 on C)
    k=len(a); y=np.arange(k); best=1e9
    for mu in range(k):
        tot=0
        for v,sl in ((a,-d*mu/k),(b,mu/k)):
            res=(v-sl*y)%1.0
            # best constant shift on circle: after W projection the block mean is free
            s=np.sort(res); m=1e9
            for j in range(k):
                u=np.concatenate([s[j:],s[:j]+1]); m=min(m,((u-u.mean())**2).sum())
            tot+=m
        best=min(best,tot)
    return best
for k in (2,3,5):
    for d in (1,2):
        a,b=rng.random(k),rng.random(k); assert abs(Delta(a,b,d)-Delta_brute(a,b,d))<1e-9
worst=0
for d in (1,2):
    for k in (2,3,4,5,8,9,11,16):
        w=0
        for t in range(25):
            mu=rng.integers(k); y=np.arange(k); sc=10**rng.uniform(-3,0)
            kind=t%3
            a=-d*mu*y/k+sc*rng.normal(size=k); b=mu*y/k+sc*rng.normal(size=k)
            if kind==1: a,b=rng.random(k),rng.random(k)
            if kind==2: a=-d*mu*y/k+sc*(y==0)*3; b=mu*y/k+sc*(y<k//2)
            def R(a,b):
                D=Delta(a,b,d); return dist2(a,b,d)/(k*D) if D>1e-10 else 0
            cur=R(a,b); st=.2
            for it in range(250):
                a2=a+st*rng.normal(size=k)*(rng.random(k)<.4); b2=b+st*rng.normal(size=k)*(rng.random(k)<.4)
                v=R(a2,b2)
                if v>cur: a,b,cur=a2,b2,v
                if it%30==29: st*=.6
            w=max(w,cur)
        print("delta",d,"k",k,"max |eta|^2/(k Delta) = %.3f"%w,flush=True); worst=max(worst,w)
print("worst",worst,"(allowed 4)")
