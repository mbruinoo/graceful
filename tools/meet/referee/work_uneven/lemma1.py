# referee A: Lemma 1 of UNEVEN from the text. Remove hub i while its leverage > L/N.
import numpy as np, math
def run(V, n, Lscale=1.0):
    N,d=V.shape; L=12*d*d*math.log(n)*Lscale; th=L/N
    S=np.ones(N,bool); G=V.T@V; taken=0
    while True:
        P=np.linalg.pinv(G,rcond=1e-13,hermitian=True)
        h=np.einsum('ij,jk,ik->i',V,P,V); h[~S]=-1
        i=int(h.argmax())
        if h[i]<=th*(1+1e-9) or not S.any(): break
        S[i]=False; G-=np.outer(V[i],V[i]); taken+=1
        if taken>N: break
    W=V[S]
    if len(W)==0: return taken, N//4+d, float("inf"), L
    U,s,_=np.linalg.svd(W,full_matrices=False); r=(s>s[0]*1e-9).sum()
    worst=(U[:,:r]**2).sum(1).max()*len(W)   # max a^2/avg a^2
    return taken, N//4+d, worst, L
rng=np.random.default_rng(1)
for scale in (1.0,0.02):
    bad=0; most=0; rows=[]
    for trial in range(20):
        d=int(rng.integers(2,5)); N=int(rng.integers(3000,8000)); n=10**6
        V=np.zeros((N,d)); V[:,0]=1
        for j in range(1,d):
            V[:,j]=(rng.random(N)<0.5)*rng.integers(0,3,N)
            k=int(rng.integers(1,60)); V[rng.choice(N,k,replace=False),j]=rng.integers(1,n//100,k)
        if trial%4==0: V[:]=1                       # equal hubs, rank 1
        if trial%4==1: V[0,1:]=n//2                 # one hub with nearly everything
        W=V.copy()
        _,s,_=np.linalg.svd(W,full_matrices=False)
        t,b,worst,L=run(V,n,scale)
        bad+= (t>b) or (worst>L*1.000001 and N>4*d); most=max(most,t/b)
    print("Lscale",scale,"failures",bad,"of 20; taken/bound max %.3f"%most)
# controls: (a) nothing removed  (b) L far too small must break the "at most half" count
rng=np.random.default_rng(2); a=b=0
for trial in range(20):
    N=5000; n=10**6; d=3
    V=np.zeros((N,d)); V[:,0]=1; V[:,1]=rng.integers(0,3,N); V[rng.choice(N,int(rng.integers(1,30)),replace=False),2]=rng.integers(100,n//100)
    U=np.linalg.svd(V,full_matrices=False)[0]
    worst=(U**2).sum(1).max()*N
    a+= worst>12*d*d*math.log(n)*0.1
    t,bd,_,_=run(V,n,1e-4*(1+0*trial)); b+= t>bd
print("control no removal: max a^2/avg above L/10 in",a,"of 20 (L =",int(12*9*math.log(10**6)),")")
print("control L/10000: removed more than N/4+d in",b,"of 20")
