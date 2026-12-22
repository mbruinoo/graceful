# leafy.py : numbers for a whole lobster, spine = list of (K, arms). Cuts the spine into groups: one node without arms | two neighbours with arms | one armed node at the very end | first and last of three with arms, middle anything.
import pair,walk
from pair import single
def groups(sp):
    """cut of the whole spine into groups that all have a ring; from the right, dynamic programming. None if there is no cut"""
    n=len(sp);nxt=[None]*(n+1);nxt[n]=(n,None)
    for i in range(n-1,-1,-1):
        K,A=sp[i]
        if not A:
            if nxt[i+1]:nxt[i]=(i+1,single(K))
            continue
        if i==n-1:
            r=pair.last(K,list(A))          # an armed node left over at the end of the spine: graceful, but not a line with a gap under every arc
            if r:nxt[i]=(n,r)
        for l in (2,3):
            if i+l<=n and nxt[i+l] and sp[i+l-1][1]:
                r=pair.ring(sp[i][0],list(A),sp[i+1][0],list(sp[i+1][1])) if l==2 and len(A)==len(sp[i+1][1]) else None
                r=r or walk.ring([(k,tuple(sorted(a))) for k,a in sp[i:i+l]])
                if r:nxt[i]=(i+l,r);break
    if not nxt[0]:return None
    i=0;P=[]
    while i<n:P.append(nxt[i][1]);i=nxt[i][0]
    return P
def build(sp):
    P=groups(sp) or groups(sp[::-1])
    if not P:return None
    return glue(P)
def glue(P):
    """each ring goes into the gap of the one before; mirrored when the last spine node stands left of the gap, so that the joining edge is as long as the new ring has nodes"""
    lo,hi=0,sum(len(a)+len(b) for a,b in P)-1;E=[];flip=False;prev=None
    for a,b in P:
        s=a+b;n=len(s);na=len(a)
        slot=[(lo+i if i<na else hi-(n-1-i)) for i in range(n)]
        if flip:slot=[lo+hi-x for x in slot]
        own={c:slot[i] for i,(c,_) in enumerate(s) if c[0] in 'xy'}
        E+=[(own[p],slot[i]) for i,(c,p) in enumerate(s) if p]
        if prev is not None:E.append((prev,own['x1']))
        prev=own[max(c for c in own if c[0]=='x')]
        if flip:lo,hi=lo+(n-na),hi-na
        else:lo,hi=lo+na,hi-(n-na)
        flip=prev<lo       # last spine node left of the gap: the next first node goes to the right end of the gap
    return E
