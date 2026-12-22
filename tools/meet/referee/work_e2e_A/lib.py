"""Referee A, e2e: rooted trees, names, and the line operations written from the definitions."""
import sys,os
from functools import lru_cache
sys.setrecursionlimit(100000)
S=os.environ.get('OUT','/tmp/e2e_A')+'/'       # where enum wrote its tables (see run.sh)
U=(1<<64)-1
def mix(x):
    x=(x+0x9e3779b97f4a7c15)&U;x=((x^(x>>30))*0xbf58476d1ce4e5b9)&U;x=((x^(x>>27))*0x94d049bb133111eb)&U;return x^(x>>31)
class T:                                     # rooted tree: tuple of children
    __slots__=('ch','n','far','h','s')
    def __init__(s,ch):
        s.ch=ch;s.n=1+sum(c.n for c in ch);s.far=1+sum(c.n-c.far for c in ch);s.h=mix((7+sum(mix(c.h) for c in ch))&U)
        s.s='('+''.join(sorted(c.s for c in ch))+')'
    near=property(lambda s:s.n-s.far)
def forests(k,mx,R):                         # multisets of trees, k nodes, list positions not above mx=(size,index)
    if k==0: yield ();return
    for a in range(min(k,mx[0]),0,-1):
        for i,t in enumerate(R[a]):
            if a==mx[0] and i>mx[1]: break
            for f in forests(k-a,(a,i),R): yield (t,)+f
def rooted(N):
    R={1:[T(())]}
    for n in range(2,N+1): R[n]=[T(f) for f in forests(n-1,(n-1,10**9),R)]
    return R
def hsh(adj,r):                              # name of a tree given by arcs, rooted at r (iterative)
    par={r:None};o=[r]
    for x in o:
        for y in adj[x]:
            if y!=par[x]: par[y]=x;o.append(y)
    s=dict.fromkeys(o,7)
    for x in reversed(o):
        h=mix(s[x]&U)
        if par[x] is None: return h,len(o)
        s[par[x]]+=mix(h)
# a line = (N, g, r, arcs): nodes on places 0..N-1, gap before place g, root r, arcs (i<j)
def flip(L): N,g,r,E=L;return N,N-g,N-1-r,[(N-1-j,N-1-i) for i,j in E]
def io(L):                                   # inside out: each side turned round
    N,g,r,E=L;f=lambda x:g-1-x if x<g else g+N-1-x
    return N,g,f(r),[(f(i),f(j)) for i,j in E]
def slot(L): N,g,r,E=L;return r if r<g else N-1-r
def depth(L): N,g,r,E=L;return g-1-r if r<g else r-g
def put(X,C,keep='X'):                       # C into the gap of X, roots joined; root of X left, root of C right of its gap
    if X[2]>=X[1]: X=flip(X)
    if C[2]<C[1]: C=flip(C)
    assert X[2]<X[1] and C[2]>=C[1]
    N,g,r,E=X;m,k,c,G=C;f=lambda x:x if x<g else x+m
    return N+m,g+k,(f(r) if keep=='X' else c+g),[(f(i),f(j)) for i,j in E]+[(i+g,j+g) for i,j in G]+[(f(r),c+g)]
def bad(L,h=None,sl=None,throat=True):       # '' when L is a graceful line (tree, lengths 1..N-1), named h, root on slot sl
    N,g,r,E=L;adj=[[] for _ in range(N)]
    if len(E)!=N-1 or sorted(abs(i-j) for i,j in E)!=list(range(1,N)): return 'lengths'
    for i,j in E:
        if not(0<=i<N and 0<=j<N): return 'place'
        if throat and not min(i,j)<g<=max(i,j): return 'gap'
        adj[i].append(j);adj[j].append(i)
    q,k=hsh(adj,r)
    if k!=N: return 'not connected'
    if h is not None and q!=h: return 'other tree'
    if sl is not None and (slot(L) if throat else r)!=sl: return 'slot'
    return ''
def slots(): return {int(l.split()[1]):int(l.split()[2]) for l in open(S+'slots.txt')}
def wits():
    W={}
    for l in open(S+'wit.txt'):
        h,n,g,r,s,*a=map(int,l.split());W[h,s]=(n,g,r,list(zip(a[::2],a[1::2])))
    return W
