# check_tail.py : the insert rules of fill.cpp (tail) against the definition: from random graceful lines, all one-node inserts by brute force; does tail (singles only) finish exactly when one exists?
from e2e import *
import random
from models import gen
r=random.Random(5);C=Counter()
def brute(T,o,todo,k):
    """can the k nodes of todo go in, all at once, old order kept (k<=2)?"""
    if k==0: return check(T,o)
    for w in todo:
        for g in range(1,len(o)+1):
            if brute(T,o[:g]+[w]+o[g:],[x for x in todo if x!=w],k-1): return True
    return False
def sub(o,E,m): p={u:i for i,u in enumerate(o)};return sorted(abs(p[a]-p[b]) for a,b in E)==list(range(1,m))
for it in range(4000):
    n=r.randint(6,13);A,v=gen('uniform',n,r);T=Tree(A,v)
    T.col=[0]*n
    for u in T.order[1:]: T.col[u]=1-T.col[T.par[u]]
    k=r.choice([1,2]);cut=[];left=set(range(n))
    while len(cut)<k:
        l=[u for u in left if u!=v and all(c not in left for c in T.ch[u])];x=r.choice(l);left.discard(x);cut.append(x)
    # a random graceful line of the rest
    ren={u:i for i,u in enumerate(sorted(left,key=T.order.index))};A2=[[ren[w] for w in A[u] if w in left] for u in sorted(left,key=T.order.index)]
    res,_,s=solve(A2,0,3,12,seed=r.randint(1,10**6))
    if res!='ok': continue
    inv={i:u for u,i in ren.items()};o=[inv[i] for i in s.line]
    for pairs in (0,1):
        if k==2 and not pairs: continue
        out=(I*n)();c=I(0);got=L_.tail(n,(I*n)(*T.par),(I*len(o))(*o),len(o),40,r.randint(1,10**6),pairs,out,ctypes.byref(c))
        ok=got==n
        if ok: assert check(T,list(out)),'tail made a wrong line'
        C[k,pairs,'brute' if brute(T,o,cut,k) else 'none','tail' if ok else 'no']+=1
for x in sorted(C): print(x,C[x])
