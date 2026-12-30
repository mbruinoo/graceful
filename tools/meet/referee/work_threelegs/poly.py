import itertools
"""Inequalities of one arrangement in halved leg lengths (vars 0..2) after eliminating the cut points (vars 3..5)."""
from core import *
from omega import norm,sat,negc
def cert_poly(ks,order,bd,tri,cuts):
    """tri,cuts = a sample; returns (parities, constraints on (A,B,C), count of inexact eliminations)"""
    b=tuple(bd.index(i) for i in range(len(bd)))
    pieces={};it=iter(cuts);cons=[];sample={};tvars=[]
    A=[var(j,2,tri[j]%2) for j in range(3)]
    for j in range(3):
        if ks[j]==1: pieces[(j,0)]=A[j]; sample[(j,0)]=tri[j]
        else:
            assert ks[j]<=3
            used=K(0); su=0
            for i in range(ks[j]-1):
                p=next(it); t=var(3+len(tvars),2,p%2); tvars.append(3+len(tvars))
                pieces[(j,i)]=t; sample[(j,i)]=p; used=add(used,t); su+=p
            pieces[(j,ks[j]-1)]=sub(A[j],used); sample[(j,ks[j]-1)]=tri[j]-su
    x,off,start=solve(ks,order,b,pieces)
    sx,_,_=solve(ks,order,b,{k:K(v) for k,v in sample.items()})
    for blk,m in pieces.items():
        xs=sx[blk][0]; ms=sample[blk]; X=x[blk]
        assert ms>=1 and 0<=xs<=(ms-1)//2 and not(xs>=1 and ms==4*xs+1)
        cons+= [add(m,K(-1)), X, sub(half(sub(m,K(1))),X)]
        if par(m)==1 and (any(X[1:]) or X[0]!=0):   # only an odd path can be 4x+1
            if xs==0 and ms<2: cons.append(neg(X))
            elif ms>=4*xs+2 or xs==0: cons.append(add(sub(m,tuple(4*v for v in X)),K(-2)))
            else: cons.append(sub(tuple(4*v for v in X),m))
    inexact=0
    cons=norm(cons); assert cons is not None
    res=[]
    tv=[t+1 for t in tvars]
    def emit(c):
        r4=prune([x[:4] for x in c])
        if r4 not in res: res.append(r4)
    seen=set()
    def project(cons,left,depth):
        cons=norm(cons)
        if cons is None: return
        key=(frozenset(cons),tuple(left))
        if key in seen: return
        seen.add(key)
        left=[v for v in left if any(c[v] for c in cons)]
        if not left: emit(cons); return
        def shadow(v,dark):
            new=[c for c in cons if c[v]==0]
            for l in (c for c in cons if c[v]>0):
                for u in (c for c in cons if c[v]<0):
                    a,b=l[v],-u[v]
                    r=[b*p+a*q for p,q in zip(l,u)]
                    if dark: r[0]-=(a-1)*(b-1)
                    new.append(tuple(r))
            return new
        ex=[v for v in left if not any(c[v]>0 for c in cons) or not any(c[v]<0 for c in cons)
            or max(c[v] for c in cons)==1 or min(c[v] for c in cons)==-1]
        if ex:
            v=ex[0]; project(shadow(v,False),[w for w in left if w!=v],depth); return
        for v in left:
            rest=[w for w in left if w!=v]
            project(shadow(v,True),rest,depth)
            if depth>=2: continue
            for sign in (1,-1):
                mb=max(-sign*c[v] for c in cons if sign*c[v]<0)
                for l in (c for c in cons if sign*c[v]>0):
                    a=abs(l[v])
                    for i in range((mb*a-a-mb)//mb+1):
                        eq=list(l); eq[0]-=i
                        w=next((w for w in left if abs(eq[w])==1),None)
                        if w is None: continue
                        f=eq[w]
                        new=[tuple(x-c[w]*f*y for x,y in zip(c,eq)) for c in cons]
                        project(new,[z for z in left if z!=w],depth+1)
    base=cons
    project(base,tv,0)
    # variants: one or two pieces held at their length in the sample (exact substitution)
    short_=[blk for blk,m in pieces.items() if sample[blk]<=8 and any(pieces[blk][4:])]
    for r in (1,2):
        for sel in itertools.combinations(short_,r):
            new=base
            for blk in sel:
                eq=list(pieces[blk]); eq[0]-=sample[blk]
                pieces_now=eq
                # equality eq=0 has coefficient +-2 on a cut variable and even constant
                w=next((w for w in range(4,7) if new and eq[w]),None)
                if w is None or new is None: new=None; break
                g=abs(eq[w])
                if any(x%g for x in eq): new=None; break
                eq=[x//g for x in eq]; f=eq[w]
                sel_new=[tuple(x-c[w]*f*y for x,y in zip(c,eq)) for c in new]
                new=norm(sel_new)
                others=[b for b in sel if b!=blk]
            if new is not None: project(new,[v for v in tv if any(c[v] for c in new)],1)
    return tuple(t%2 for t in tri),res,0

def prune(cons):
    S=[]
    for c in sorted(cons,key=lambda c:(sum(map(abs,c[1:])),c[0])):
        if sat(S+[negc(c)]): S.append(c)
    for c in list(S)[::-1]:
        T=[d for d in S if d!=c]
        if not sat(T+[negc(c)]): S=T
    return sorted(S)
