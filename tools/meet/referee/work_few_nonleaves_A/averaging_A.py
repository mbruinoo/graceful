"""Referee A: the averaging step of 5.5 with J small and h just above 18 L J^3. usage: python3 -I averaging_A.py
Components placed whole, one z each; all four lists checked together at every depth, against 3.2 h/J."""
import numpy as np
def trial(comps,J,rng):
    """comps: list of (number with share z, number with share 1-z, inner edges, tasks per node)"""
    h=sum(a+b for a,b,_ in comps); A=np.array(comps); z=(2*rng.integers(0,J,len(A))+1)/(2*J); worst=0
    sh=1/(10*J); g=np.linspace(0,1,40*J+1)
    def dev(f,w):
        w=w.astype(float); s0=w.sum(); i=np.argsort(f); f=f[i]; c=np.concatenate([[0],np.cumsum(w[i])])
        up=c[np.searchsorted(f-sh,g,'right')]; lo=c[np.searchsorted(f+sh,g,'right')]          # all shifts within +-1/(10J), worst way
        return max((up-s0*g).max(),(s0*g-lo).max())
    f=np.concatenate([z,1-z]); n=np.concatenate([A[:,0],A[:,1]])
    worst=max(dev(f,n),dev(f,2*n),dev(np.concatenate([f,abs(1-2*z)]),np.concatenate([2*n,A[:,2]])),dev(abs(1-2*z),A[:,2]))
    return worst/(3.2*h/J)
rng=np.random.default_rng(1)
for J in(4,10):
    for L in(1,2,7,40):
        H=18*L*J**3
        sets={'all equal, size L':[((L+1)//2,L//2,L-1)]*(H//L+1),'all equal, stars':[(1,L-1,L-1)]*(H//L+1),'one of size L, rest single':[((L+1)//2,L//2,L-1)]+[(1,0,0)]*(H-L+1)}
        for k,c in sets.items():
            r=[trial(c,J,rng) for _ in range(60)]; print(f"J={J} L={L} {k}: components {len(c)}, worst error / allowed: median {np.median(r):.2f}, max {max(r):.2f}, over 1 in {sum(x>1 for x in r)} of 60")
