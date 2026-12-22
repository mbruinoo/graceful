"""Referee lobster_A: the labelling the proof prescribes, written from WRITEUP.md's text only.
A ring is (near, far): lists of slots from the outer end inwards / from the gap outwards.  Every slot holds a node name;
the tree is built SEPARATELY from the parameters and the labelling is tested on it from the definition."""
import random
from math import gcd
from functools import reduce

# ---------- the bare tree, from the parameters only.  Spine word: list of (K, [arm sizes]) ----------
def tree(word):
    E=[];S=[]
    for i,(K,arms) in enumerate(word):
        S.append(('x',i))
        if i:E.append((('x',i-1),('x',i)))
        for k in range(K):E.append((('x',i),('l',i,k)))
        for j,a in enumerate(arms):
            assert a>=1
            E.append((('x',i),('c',i,j)))
            for t in range(a):E.append((('c',i,j),('al',i,j,t)))
    return S,E
def canon(E,root):
    adj={}
    for a,b in E:adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
    order=[(root,None)];
    for v,p in order:
        for w in adj.get(v,[]):
            if w!=p:order.append((w,v))
    code={}
    ids=canon.ids
    kids={}
    for v,p in reversed(order):
        k=tuple(sorted(kids.get(v,[])));c=ids.setdefault(k,len(ids));kids.setdefault(p,[]).append(c);code[v]=c
    return code[root],len(order)
canon.ids={}
def check(word,line,throat=True):
    """line: list slot -> (role, parent slot or None, spine index or None). From the definition: lengths 1..n-1 once each,
    connected, rooted at x1 isomorphic to the tree (the spine nodes are matched one by one: marked by a label test)."""
    n=len(line);E=[(i,p) for i,(sp,p) in enumerate(line) if p is not None]
    if len(E)!=n-1 or sorted(abs(a-b) for a,b in E)!=list(range(1,n)):return False
    S,T=tree(word)
    if len(T)!=n-1:return False
    sp={s:i for i,(s,p) in enumerate(line) if s is not None}
    if sorted(sp)!=list(range(len(word))):return False
    # rooted isomorphism at x1 and at the last spine node, spine marked by an extra unique tail
    def mark(E,f):
        E=list(E)
        for i in range(len(word)):
            prev=f(i)
            for t in range(3+i):E.append((prev,('m',i,t)));prev=('m',i,t)
        return E
    a=canon(mark(E,lambda i:sp[i]),sp[0]);b=canon(mark(T,lambda i:('x',i)),('x',0))
    if a!=b or b[1]!=n+sum(3+i for i in range(len(word))):return False
    if throat:
        if not any(all(min(a,b)<=g<max(a,b) for a,b in E) for g in range(n-1)) and n>1:return False
    return True

# ---------- rings are stored as (near list, far list) of (spine index or None, parent reference) -----------
# parent reference: ('N',i) = near slot i, ('F',i) = far slot i
def assemble(rings,last=None):
    """Step 0: nest.  rings: list of (near,far,s) with x1 on near[0] and the last spine node beside the gap."""
    n=sum(len(r[0])+len(r[1]) for r in rings)+(len(last) if last else 0)
    line=[None]*n;lo=0;hi=n-1;flip=False;base=0;prev=None
    for near,far,s in rings:
        nn,nf=len(near),len(far);size=nn+nf
        pos={}
        for i in range(nn):pos[('N',i)]=lo+i if not flip else hi-i
        for i in range(nf):pos[('F',i)]=(hi-nf+1+i) if not flip else lo+nf-1-i
        lastpos=None
        for side,L in (('N',near),('F',far)):
            for i,(sp,par) in enumerate(L):
                p=pos[par] if par else None
                if sp==0:p=prev
                line[pos[(side,i)]]=(None if sp is None else base+sp,p)
                if sp==s-1:lastpos=pos[(side,i)]
        base+=s;prev=lastpos
        if not flip:lo+=nn;hi-=nf
        else:lo+=nf;hi-=nn
        # last spine node is beside the gap: at lo-1 or hi+1. The next x1 goes to the far end.
        assert lastpos in (lo-1,hi+1)
        flip=(lastpos==lo-1)
    if last:
        m=len(last);pos=(lambda i:hi-i) if flip else (lambda i:lo+i)
        for i,(sp,p) in enumerate(last):line[pos(i)]=((base if sp==0 else None),(prev if sp==0 else pos(p)))
    return line

def single(K):return ([(0,None)],[(None,('N',0))]*K,1)

def thm2(a,b,K1,K2):
    """x1 has arms a, x2 arms b, len(a)==len(b)."""
    g=reduce(gcd,a+b);m=len(a);assert len(b)==m
    u=sum(a)//g;v=sum(b)//g
    if K1<v-m or K2<u-m:return None
    near=[None]*(u*(g+1)+1);far=[None]*(v*(g+1)+1)
    for t in range(u+1):near[t*(g+1)]=(None,('F',0))
    near[0]=(0,None)
    for s in range(v+1):far[s*(g+1)]=(None,('N',0))
    far[0]=(1,('N',0))
    nn=ff=0
    for ai,bi in zip(a,b):
        post=(u-nn)*(g+1);assert post>0
        for _ in range(bi//g):
            for i in range(g):far[ff*(g+1)+1+i]=(None,('N',post))
            ff+=1
        post=ff*(g+1);assert post>0
        for _ in range(ai//g):
            for i in range(g):near[(u-nn-1)*(g+1)+1+i]=(None,('F',post))
            nn+=1
    assert None not in near and None not in far
    near+=[(None,('F',0))]*(K2-(u-m));far+=[(None,('N',0))]*(K1-(v-m))
    return near,far,2

# ---------- Theorem 1: explicit lengths ----------
def explicit(a,b,d=()):
    """ups for a, downs for b (x2's arms) and d (x3's arms); all lengths are multiples of g+1.  REFEREE'S explicit choice."""
    c=[*a]+[-x for x in b]+[-x for x in d];g=reduce(gcd,map(abs,c));c=[x//g for x in c]
    k=len(c);M=max(map(abs,c));R=2*M*M+1;W=sum(x for x in c if x>0);V=-sum(x for x in c if x<0);T=R**(k-1)
    y=[0]*k
    for i in range(1,k):y[i]=c[0]*R**(i-1)
    y[0]=-sum(c[i]*R**(i-1) for i in range(1,k))
    z=[(T*(V if c[i]>0 else W)+y[i])*(g+1) for i in range(k)]
    assert min(z)>0 and sum(x*t for x,t in zip(c,z))==0
    bound=(g+1)*(max(V,W)+1)*R**(k-1);assert max(z)<bound
    return g,z,bound,max(V,W)
def loops(a,b,d,z,g,starts,rnd=None):
    """walk as in Steps 3 and 4.  Returns moves: list of (position, arm index) or None if a condition breaks."""
    k=len(a)+len(b)+len(d);A=len(a);B=len(b)
    size=[x//g for x in (*a,*b,*d)];mv=[]
    cent={z[i] for i in range(A)}|{-z[A+i] for i in range(B)};seen=set()
    if len(cent)<A+B or len(set(z[A+B:]))<len(d):return None
    for x0 in starts:
        left=size[:];x=x0
        order=[i for i in range(A+B,k) for _ in range(size[i])]
        while True:
            if x==0 or x in cent or x in seen:return None
            seen.add(x)
            if order:i=order.pop()
            else:
                op=[i for i in (range(A) if x<0 else range(A,A+B)) if left[i]]
                if not op:return None                      # stuck
                i=rnd.choice(op) if rnd else op[0]
            left[i]-=1;mv.append((x,i));x+=z[i] if i<A else -z[i]
            if not any(left):break
        if x!=x0:return None
    return mv
def least(a,b,d,z,mv,three):
    """least K1,K2,K3 for these moves"""
    A=len(a);B=len(b);pos=[x for x,_ in mv]
    q=max([0]+list(z[:A])+[x for x in pos if x>0]);p=max([0]+list(z[A:A+B])+[-x for x in pos if x<0]);r=max([0]+list(z[A+B:]))
    return q-A-sum(x>0 for x in pos),p-B-sum(x<0 for x in pos),(r-len(d)) if three else None
def ring1(a,b,d,z,mv,K,three):
    """starting line plus hand-over; K=(K1,K2[,K3])"""
    A=len(a);B=len(b);pos=[x for x,_ in mv];L=least(a,b,d,z,mv,three)
    if any(k<l for k,l in zip(K,L)):return None
    q=K[0]+A+sum(x>0 for x in pos);p=K[1]+B+sum(x<0 for x in pos)
    near=[(0,None)]+[None]*p
    if three:
        r=K[2]+len(d);near.append((2,('F',r)));far=[(None,('N',p+1))]*r+[(1,('N',0))]+[(None,('N',0))]*q;X2=r
    else:far=[(1,('N',0))]+[(None,('N',0))]*q;X2=0
    for j in range(1,p+1):near[j]=(None,('F',X2))
    where=lambda i:('F',X2+z[i]) if i<A else ('N',z[i]) if i<A+B else ('F',X2-z[i])
    for x,i in mv:
        if x<0:near[-x]=(None,where(i))
        else:far[X2+x]=(None,where(i))
    return near,far,3 if three else 2

# ---------- the end node ----------
def endpiece(K,a):
    m=len(a);n=K+m+sum(a)
    if m==0:return [(0,None)]+[(None,0)]*K
    if m==1:return [(0,None)]+[(None,n-K)]*a[0]+[(None,0)]*(K+1)
    top=n-n%2;ys=[top-2*i for i in range(m)]
    if ys[-1]<=0:return None
    par={};s=0
    for y,x in zip(ys,a):
        if x%2:
            if y//2 in par or y//2 in ys:return None
            par[y//2]=y
        for _ in range(x//2):
            s+=1
            while y-s in ys:s+=1
            for t in (s,y-s):
                if t<=0 or t in par or t in ys:return None
                par[t]=y
            if s==y-s:return None
    return [(0,None)]+[(None,par.get(i,0)) for i in range(1,n+1)]
