# explicit CP solutions written from the report text; each returns list sig (index i-1) or None if table malformed
from ref import *
def from_rows(n,rows):
    sig=[0]*(n+1)
    for lo,hi,c in rows:
        for i in range(lo,hi+1):
            if i<1 or i>n or sig[i]!=0: return None
            sig[i]=i+c
    if 0 in sig[1:]: return None
    return sig[1:]
def rot(h):
    n=2*h+1; # s=0, n=2h+1
    return [i+h+1 if i<=h else i-h for i in range(1,n+1)]
def ident(h,s):
    n=2*h+1-s; return list(range(1,n+1))
def lemmaB(xs):
    L=len(xs); nxt={}
    ev=list(range(0,L,2)); od=list(range(1,L,2))
    for a,b in zip(ev,ev[1:]): nxt[a]=b
    for a,b in zip(od,od[1:]): nxt[b]=a   # going down: od[j+1]->od[j]
    # top turn: top even -> top odd ; bottom: x1->x0
    nxt[ev[-1]]=od[-1]
    nxt[od[0]]=ev[0]
    return nxt
def bous_perm(n,xs_of_class):
    pass
def bous(h):
    n=h+2; xs=list(range(1,n+1)); nxt=lemmaB(xs)
    sig=[0]*n
    for a,b in nxt.items(): sig[xs[a]-1]=xs[b]
    return sig
def bq(h,s):
    n=2*h+1-s; q=h+1-s
    if q<1: return None
    Q=q//2; r=q if q%2==1 else q-1
    if r<1 or (n-Q)%r!=0 or n-Q<2*r: return None
    sig=list(range(1,n+1))
    for a in range(1,Q+1):
        xs=list(range(a,n-Q+a+1,r)); nxt=lemmaB(xs)
        for i,j in nxt.items(): sig[xs[i]-1]=xs[j]
    return sig
def s1(h):
    if h%2==0:
        p=h//2; n=4*p
        rows=[(1,p,2*p),(p+1,p+1,-1),(p+2,2*p+1,2*p-1),(2*p+2,3*p,-2*p-1),(3*p+1,4*p,-2*p)]
    else:
        p=(h-1)//2; n=4*p+2
        rows=[(1,p,2*p+1),(p+1,p+1,0),(p+2,2*p+2,2*p),(2*p+3,3*p+2,-2*p-2),(3*p+3,4*p+2,-2*p-1)]
    return from_rows(n,rows)
def s2(h):
    if h%2==0:
        p=h//2; n=4*p-1
        rows=[(1,p-2,2*p+1),(p-1,p-1,3),(p,p+1,0),(p+2,2*p+1,2*p-2),(2*p+2,2*p+2,-1),(2*p+3,3*p+1,-2*p-2),(3*p+2,4*p-1,-2*p+1)]
    else:
        p=(h-1)//2; n=4*p+1
        rows=[(1,p,2*p+4),(p+1,p+3,-1),(p+4,p+5,-6),(p+6,2*p+2,2*p-1),(2*p+3,2*p+5,-1),(2*p+6,3*p+2,-2*p-5),(3*p+3,4*p+1,-2*p)]
    return from_rows(n,rows)
def explicit(h):
    """dict s -> list of (name, sig) valid-by-construction attempts"""
    out={}
    def add(s,name,sig):
        if sig is not None: out.setdefault(s,[]).append((name,sig))
    add(0,'rot',rot(h))
    add(1,'s1',s1(h)); add(2,'s2',s2(h))
    add(h,'ident_h',ident(h,h)); add(h+1,'ident_h1',ident(h,h+1))
    if h>=1: add(h-1,'bous',bous(h)) 
    for s in range(1,h+2):
        add(s,'BQ',bq(h,s))
    return out
