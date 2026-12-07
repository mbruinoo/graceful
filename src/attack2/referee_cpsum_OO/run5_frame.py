from cpref import *
import sys
MMAX=int(sys.argv[1]) if len(sys.argv)>1 else 150

def valid_block(legs, m):
    """legs: list of (inner u, outer v). definition: labels {u}u{v}=[m+1,m+2k]; d=|v-u|; set of d = set of outer; d<u."""
    k=len(legs)
    labels=sorted([u for u,v in legs]+[v for u,v in legs])
    if labels!=list(range(m+1,m+2*k+1)): return False
    ds=[abs(v-u) for u,v in legs]
    if sorted(ds)!=sorted(v for u,v in legs): return False
    if len(set(ds))!=k: return False
    return all(d<u for d,(u,v) in zip(ds,legs))

def frame_legs(m,t,P,f,g,sig):
    """sig: dict/list i->sigma(i) for i=1..2m+1-t ; f: i->f(i) ; g: e->g(e)"""
    w0=3*m+1+t
    legs=[]
    for i in range(1,t+1):
        legs.append((w0+m+i+f(i), m+i))
    for e in P:
        legs.append((2*m+1+t+e-g(e), w0+e))
    for i in range(1,2*m+1-t+1):
        legs.append((2*m+2*t+i+sig[i], m+t+i))
    return legs

def lower(m,s,tau):   # 1<=s<=m+1, tau = CP(m,s) solution (list tau[0..n-1])
    t=s
    P=[m+2-t+2*j for j in range(t)]
    f=lambda i: m+t+2-2*i
    gd={m-t+2*j:j for j in range(1,t+1)}
    assert sorted(gd)==P
    sig={i+1:int(tau[i]) for i in range(len(tau))}
    assert len(sig)==2*m+1-t
    return frame_legs(m,t,P,f,lambda e:gd[e],sig)

def upper(m,s,tau):   # 0<=s<=m
    a=m-s; t=m+1+a
    Pup=list(range(1,a+1))+list(range(a+1,2*m+1-a+1,2))+list(range(2*m+2-a,2*m+2))
    assert len(Pup)==t and len(set(Pup))==t
    n=len(tau); assert n==t
    gd={}
    for j in range(1,t+1):
        gd[j+int(tau[j-1])-a-1]=j
    assert sorted(gd)==sorted(Pup)
    fd={i: int(tau[t+1-i-1])-i+m+1 for i in range(1,t+1)}
    sig={i:i for i in range(1,s+1)}
    return frame_legs(m,t,sorted(Pup),lambda i:fd[i],lambda e:gd[e],sig)

fails=[]; cover_bad=[]; nb=0
for m in range(1,MMAX+1):
    got=set()
    for s in range(1,m+2):
        rule,tau=select_and_solve(m,s)
        assert tau is not None and is_cp(tau,m,s),(m,s)
        legs=lower(m,s,tau); k=2*m+1+s
        nb+=1
        if len(legs)!=k or not valid_block(legs,m): fails.append(('lower',m,s,k))
        else: got.add(k)
    for s in range(0,m+1):
        rule,tau=select_and_solve(m,s)
        legs=upper(m,s,tau); k=4*m+2-s
        nb+=1
        if len(legs)!=k or not valid_block(legs,m): fails.append(('upper',m,s,k))
        else: got.add(k)
    miss=[k for k in range(2*m+2,4*m+3) if k not in got]
    if miss: cover_bad.append((m,miss))
print('frame blocks checked',nb,'(m<=%d)'%MMAX,'invalid blocks',len(fails),fails[:10],'m with some k in [2m+2,4m+2] missing',len(cover_bad),cover_bad[:5])
