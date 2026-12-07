import sys, io, contextlib
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/spiderEq5')
with contextlib.redirect_stdout(io.StringIO()):
    from sym import fam,umax,a,u
import sympy as sp
from rule5 import deal as rdeal
import time
KM=int(sys.argv[1])
# lambdify
LF={}
for r,F in fam.items():
    LF[r]={L:([sp.lambdify((a,u),e) for e in n],[sp.lambdify((a,u),e) for e in x]) for L,(n,x) in F.items()}
UM={r:{f:sp.lambdify(a,e) for f,e in umax[r].items()} for r in umax}
def build(K):
    if K==1: return [([5,4,3,2,1],[5,1,4,2,3])]
    if K==2: return [([10,4,3,2,1],[10,6,3,5,4]),([9,8,7,6,5],[9,1,8,2,7])]
    A,r=divmod(K-3,3); r='3a+%d'%(3+r)
    legs=[]
    for f in 'ABC':
        for uu in range(1,int(UM[r][f](A))+1):
            n,x=LF[r][f]; legs.append(([int(g(A,uu)) for g in n],[int(g(A,uu)) for g in x]))
    for t in ('T1','T2','T3'):
        n,x=LF[r][t]; legs.append(([int(g(A,0)) for g in n],[int(g(A,0)) for g in x]))
    return legs
def check(legs,K,L=5):
    m=K*L
    if len(legs)!=K: return 'count'
    if sorted(v for n,_ in legs for v in n)!=list(range(1,m+1)): return 'numbers'
    if sorted(v for _,x in legs for v in x)!=list(range(1,m+1)): return 'labels'
    for n,x in legs:
        p=0
        for i in range(L):
            if abs(x[i]-p)!=n[i]: return 'move'
            if i and n[i]>=n[i-1]: return 'dec'
            p=x[i]
    return None
bad=[];same=0;t=time.time()
for K in range(1,KM+1):
    lg=build(K); e=check(lg,K)
    if e: bad.append((K,e))
    if sorted(map(repr,lg))==sorted(map(repr,rdeal(K))): same+=1
print('K=1..%d invalid:'%KM,bad[:10],'identical to rule5.deal as leg multisets:',same,'of',KM,'%.0fs'%(time.time()-t))
