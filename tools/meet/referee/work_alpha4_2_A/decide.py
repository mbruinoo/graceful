# the words without a chain: parity trees, and a complete SAT search for the rest.  usage: decide.py missed27.txt
import sys,time
from collections import Counter
from words import *
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
def colours(a):
    c=[None]*len(a);c[0]=0;st=[0]
    while st:
        x=st.pop()
        for y in a[x]:
            if c[y] is None:c[y]=1-c[x];st.append(y)
    return c
def parity(a):
    """one colour all even degree, other all odd, and m(m-1)/2 - l(l-1)/2 odd"""
    c=colours(a);m=len(a)-1
    for odd in (0,1):
        if all(len(a[v])%2==(c[v]==odd) for v in range(len(a))):
            l=c.count(odd);return (m*(m-1)//2-l*(l-1)//2)%2==1
    return False
import random
SOLVER='cd153'
def solve(a):
    n=len(a);m=n-1;c=colours(a);size=[c.count(0),c.count(1)]
    E=[(x,y) if c[x]==0 else (y,x) for x in range(n) for y in a[x] if x<y]
    top=[0]
    def new():top[0]+=1;return top[0]
    X=[[new() for i in range(size[c[v]])] for v in range(n)];Y=[[new() for s in range(m)] for e in E];cl=[]
    def one(lits,exact):
        nonlocal cl
        if exact:cl.append(list(lits))
        r=CardEnc.atmost(list(lits),1,top_id=top[0],encoding=EncType.seqcounter);top[0]=max(top[0],r.nv);cl+=r.clauses
    for v in range(n):one(X[v],True)
    for col in (0,1):
        for i in range(size[col]):one([X[v][i] for v in range(n) if c[v]==col],True)
    for e,(x,y) in enumerate(E):
        one(Y[e],True)
        for s in range(m):
            for i in range(size[0]):
                j=s-i
                cl.append([-Y[e][s],-X[x][i]]+([X[y][j]] if 0<=j<size[1] else []))
    for s in range(m):one([Y[e][s] for e in range(len(E))],True)
    for v in range(n):   # leaves at one node may be taken in increasing order
        L=[u for u in a[v] if len(a[u])==1]
        for u,w in zip(L,L[1:]):
            for i in range(size[c[u]]):
                for j in range(i+1):cl.append([-X[u][i],-X[w][j]])
    with Solver(name=SOLVER,bootstrap_with=cl) as S:
        if not S.solve():return None
        mod=set(l for l in S.get_model() if l>0)
    num=[next(i for i,l in enumerate(X[v]) if l in mod) for v in range(n)]
    f=to_alpha(c,num);edges=[(x,y) for x,y in E]
    assert alpha_ok(n,edges,f)
    return f
trees={};npar=0;words=0
for line in open(sys.argv[1]):
    w=line.split()[0];words+=1;a=wordtree(w)
    trees.setdefault(canon(a),(a,w))
P={k for k,(a,w) in trees.items() if parity(a)}
print('words without chain',words,'distinct trees',len(trees),'with the parity property',len(P))
lab=[];none=[]
for k,(a,w) in sorted(trees.items(),key=lambda t:(len(t[1][0]),t[1][1])):
    if k in P:
        if len(a)<=15: assert solve(a) is None
        continue
    t0=time.time()
    (lab if solve(a) else none).append((len(a),w,k))
    print(len(a),w,'labelled' if lab and lab[-1][2]==k else 'NONE','%.1fs'%(time.time()-t0),flush=True)
print('non-parity without chain but labelled:',len(lab),sorted(Counter(x[0] for x in lab).items()))
print('no alpha-labelling:',len(none),sorted(Counter(x[0] for x in none).items()))
import exc
listed={c for _,c,_,_ in exc.out}
print('equal to the listed trees of the class:',{x[2] for x in none}==listed)
