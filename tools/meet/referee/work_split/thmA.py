"""Theorem A construction in exact fractions, with a control; lower bounds of sections 1 and 5 against an LP."""
import random,itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
rng=random.Random(3)
def build(L,low,high,l0,h0):
    """low/high: list of (c,o). returns deviation from exactness or None if condition fails"""
    DL=sum(F(c*abs(o),L-abs(o)) for c,o in low); DH=sum(F(c*abs(o),L-abs(o)) for c,o in high)
    if DL>h0 or DH>l0: return None
    num=[F(0)]*L; ln={}; 
    def put(side,o,y,m):
        z=y+o if side=='l' else L-1-y+o
        assert 0<=y<L and 0<=z<L and m>=0; num[y]+=m; ln[z]=ln.get(z,0)+m
    for side,lst in (('l',low),('h',high)):
        for c,o in lst:
            f=F(c,L-abs(o))
            if side=='l': ys=range(0,L-o) if o>=0 else range(-o,L)
            else: ys=range(o,L) if o>=0 else range(0,L+o)
            for y in ys: put(side,o,y,f)
            for y in range(L):
                if y not in ys: put('h' if side=='l' else 'l',0,y,f)
    for side,rest in (('l',l0-DH),('h',h0-DL)):
        for y in range(L): put(side,0,y,F(rest)/L)
    used=sum(c for c,o in low+high)+l0+h0; assert used==L
    return sum(abs(v-1) for v in num)+sum(abs(ln.get(z,0)-1) for z in range(L))
ok=bad=0
while ok<600:
    L=rng.randint(3,40); low=[];high=[]
    for lst in (low,high):
        for _ in range(rng.randint(0,4)): lst.append((rng.randint(0,L//4),rng.randint(-(L-1),L-1)))
    rest=L-sum(c for c,o in low+high)
    if rest<0: continue
    l0=rng.randint(0,rest); r=build(L,low,high,l0,rest-l0)
    if r is None: bad+=1; continue
    assert r==0,r; ok+=1
print('Theorem A exact',ok,'condition failed',bad)
def lp(n,core,edges,leafc):
    """core: numbers of core nodes; minimal misses of a fractional split of leaves over free numbers"""
    free=[b for b in range(n) if b not in core]; H=len(core); B=len(free); nx=H*B; nv=nx+2*(n-1)
    A=np.zeros((H+B+n-1,nv)); rhs=np.zeros(H+B+n-1)
    for h in range(H):
        for j,b in enumerate(free):
            A[h,h*B+j]=1; A[H+j,h*B+j]=1; A[H+B+abs(b-core[h])-1,h*B+j]=1
    rhs[:H]=leafc; rhs[H:H+B]=1; rhs[H+B:]=1
    for u,v in edges: rhs[H+B+abs(core[u]-core[v])-1]-=1
    for l in range(n-1): A[H+B+l,nx+l]=-1; A[H+B+l,nx+n-1+l]=1
    r=linprog(np.r_[np.zeros(nx),np.ones(2*(n-1))],A_eq=A,b_eq=rhs,method='highs'); assert r.status==0; return r.fun
def lb5(n,core,edges,leafc):
    best=0
    for t in range(1,n):
        lo=sum(1 for u,v in edges if abs(core[u]-core[v])>=n-t)
        av=0
        for c,x in zip(leafc,core):
            # largest number of leaf numbers that give length >= n-t
            av+=min(c,sum(1 for b in range(n) if abs(b-x)>=n-t and b not in core))
        av2=sum(c for c,x in zip(leafc,core) if min(x,n-1-x)<t)
        assert av<=av2
        best=max(best,2*(t-lo-av2))
    return best
worst=-9; pos=0
for it in range(250):
    N=rng.randint(2,9); par=[None]+[rng.randrange(v) for v in range(1,N)]; leafc=[rng.choice([0,0,1,3,10,20]) for _ in range(N)]; n=N+sum(leafc)
    if n<=N or n>150: continue
    core=rng.sample(range(n),N); edges=[(par[v],v) for v in range(1,N)]
    if len({abs(core[u]-core[v]) for u,v in edges})<0: pass
    a=lp(n,core,edges,leafc); b=lb5(n,core,edges,leafc); assert a>=b-1e-6,(a,b,core,edges,leafc); pos+=b>0
print('section 5 bound never exceeds LP optimum; positive in',pos)
# section 1: path cores, leaves only at the low end; lower bound vs LP, and the stars
for N,every in ((30,6),(60,6)):
    p=(N+1)//2; zig=[N-1-v//2 if v%2 else v//2 for v in range(N)]
    c=[0]*N; idx=range(0,N,every)
    for v in idx: c[v]=600//len(idx)
    L=sum(c); n=N+L; core=[x if x<p else x+L for x in zig]; edges=[(v-1,v) for v in range(1,N)]
    co=sum(c[v]*(p-1-zig[v]) for v in range(N) if c[v]); assert all(zig[v]<p for v in idx)
    print('path',N,'lower',round(2*co/(L+N),2),'LP',round(lp(n,core,edges,c),2),'2avg',round(2*co/L,2))
for N in (20,40):
    p=(N+1)//2; zig=[N-1-v//2 if v%2 else v//2 for v in range(N)]; c=[0]*N; c[0]=400; core=[x if x<p else x+400 for x in zig]
    print('star on 0, path',N,'LP',round(lp(N+400,core,[(v-1,v) for v in range(1,N)],c),2))
