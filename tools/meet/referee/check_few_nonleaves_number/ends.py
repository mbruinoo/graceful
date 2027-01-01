"""Section 4: (a) all long lengths near N are paid, with the windows of 4.2, on a small scale;
(b) balanced components and matching in reverse order (4.4) on random components, small constants."""
import random
from collections import Counter
import numpy as np

def pay(S,lam,s0,s1,ratio):
    """all numbers doubled, so the two grids are the even and the odd ones. Scales s0, 2 s0, ..., T = ratio*S (text: 1024 S)"""
    T=ratio*S; lowleaf=[];highleaf=[];paid=[0,2];use=Counter()
    lows={0,2}; highs={2}
    for j in range(1,2*s0):
        if j!=2: highleaf.append(j); paid.append(j)
    s=s0
    while s<=T:
        if s<s1: lo,hi=[0],[1]
        else:
            k=s//lam; a=-(-154*s//1000); a+=(3-a)%12; lo=[a+12*i for i in range(k)]; assert lo[-1]<=.155*s
            a=-(-96*s//1000); hi=[a+i for i in range(k)]; assert hi[-1]<=.097*s
            lows|={2*p for p in lo}; highs|={2*p for p in hi}
        for side,A,B in((lo,2*s,3*s),(hi,3*s,4*s)):
            if s==T and side is hi: B=3*s+1
            for g in(0,1):
                js=[j for j in range(A,B) if j%2==g]; P=sorted(side,reverse=True); n=len(js); last=-1
                for i,j in enumerate(js):
                    p=P[i*len(P)//n]; d=j-2*p; assert d>last; last=d
                    (highleaf if side is lo else lowleaf).append(d); paid.append(j); use[(side is lo),p]+=1
        s*=2
    assert sorted(paid)==list(range(3*T+1))                       # every deficit to 3T/2, once
    assert len(set(lowleaf))==len(lowleaf) and len(set(highleaf))==len(highleaf)
    L,H=set(lowleaf),set(highleaf)
    assert not L&lows and not H&highs and max(max(L),max(H))<2*1.42*T
    for X in(L,H,lows,highs): assert not any(2*1.371*S<=x<=2*1.379*S for x in X)
    assert not any(.39*T*2<=x<=2*(.39*T+S/1e5)+2 or 2*1.40*T<=x<=2*1.41*T for x in H|highs-{0})
    return len(paid)

def strip(rng,ncomp,J,B):
    """components of up to 12 nodes, nodes at b0-t; free places of R<j<2W matched in reverse order"""
    comps=[]
    for _ in range(ncomp):
        m=rng.randrange(1,13); comps.append([None]+[rng.randrange(i) for i in range(1,m)])
    h=sum(map(len,comps)); W=B*h; R=W//(40*J); Q=10*W
    inp=set(); out=set()                                          # values v on the integer grid (interior coordinate)
    key=lambda v:v if v<Q-v else Q-v
    for C in comps:
        z=(2*rng.randrange(J)+1)/(2*J); ts=[]; col=[]
        for i,pa in enumerate(C):
            c=0 if pa is None else 1-col[pa]; col.append(c); f=z if c==0 else 1-z
            closed=(rng.choice('LH'),rng.randrange(-R//4,R)) if rng.random()<.4 else None
            task=(rng.choice('abc'),rng.randrange(1,R)) if rng.random()<.5 else None
            tries=0
            while True:
                tries+=1; assert tries<200
                t=int(f*W)+rng.randrange(-W//(20*J),W//(20*J)+1)
                I=[Q-t]; O=[]
                if pa is not None: O.append(abs(t-ts[pa]))
                if closed: O.append(t-closed[1] if closed[0]=='H' else Q-t-closed[1])
                if task:
                    k,j=task
                    if k=='a': O.append(Q-t-j)
                    if k=='b': O.append(t-j)
                    if k=='c': I.append(Q-t-j)
                if len(set(I))==len(I) and len(set(O))==len(O) and not inp&set(I) and not out&set(O): break
            assert all(R<key(v)<W for v in I+O)
            inp|=set(I); out|=set(O); ts.append(t)
    # equalise the two counts (in the proof they agree, since the whole tree has one more node than edges)
    while len(inp)!=len(out):
        X=inp if len(inp)<len(out) else out; v=rng.randrange(R+1,W)
        if v not in X: X.add(v)
    dep=np.arange(R+1,2*W)
    def free(X):
        d=np.concatenate([dep,dep]); s=np.concatenate([np.zeros(len(dep),int),np.ones(len(dep),int)])
        keep=np.ones(len(d),bool)
        for v in X:
            if v<=Q-v: keep[v-R-1]=False
            else: keep[len(dep)+Q-v-R-1]=False
        d,s=d[keep],s[keep]; o=np.lexsort((s,d)); return d[o],s[o]
    a,sa=free(inp); b,sb=free(out); assert len(a)==len(b)
    fa=np.searchsorted(a,dep,'right'); fb=np.searchsorted(b,dep,'right'); eps=int(abs(fa-fb).max())
    mu=max(100*eps,1000); beta=mu//10; n=len(a); idx=np.arange(n)
    st=idx//beta*beta; en=np.minimum(st+beta,n); m=st+en-1-idx
    l,sl=b[m],sb[m]; off=np.where(sa==0,a-l,l-a); assert abs(off).max()<=mu
    ref=(sa!=sl).astype(int); k=(idx//beta)*(2*(2*mu+1))+ref*(2*mu+1)+off+mu
    assert np.unique(k,return_counts=True)[1].max()<=2
    return h,eps,mu,int(abs(off).max())
if __name__=='__main__':
    print("lengths near N paid once each:",pay(2**16,12500,2**8,2**15,16))
    rng=random.Random(2)
    print("strip (nodes, prefix difference, mu, largest offset):",[strip(rng,n,20,2000) for n in(30,60,120)])
