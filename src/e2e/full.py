#!/usr/bin/env python3
"""full.py : the all-sizes statements about full branches (WRITEUP.md section 5), checked from the definition.
  full.py count N     exact: how many rooted trees on n <= N nodes are full (root on every slot of its side of a line with a throat)
  full.py join N      Theorem J on every pair of full rooted trees with at most N nodes each, every slot
  full.py rand K      K random towers of Theorem J, and trees of Corollary V"""
from slots import *
from collections import defaultdict
def rooted(n,memo={}):
    if n==1: return ['()']
    if n in memo: return memo[n]
    R=set()
    def go(left,mx,parts):                               # multiset of branches
        if left==0: R.add('('+''.join(sorted(parts))+')');return
        for k in range(min(left,mx[0]),0,-1):
            l=rooted(k)
            for i,x in enumerate(l):
                if k==mx[0] and i>mx[1]: break
                go(left-k,(k,i),parts+[x])
    go(n-1,(n-1,10**9),[]);memo[n]=sorted(R);return memo[n]
def nodes_par(nm):
    st=[];p=[]
    for c in nm:
        if c=='(': p.append(st[-1] if st else 0);st.append(len(p))
        else: st.pop()
    return [0]+p
def lines(nm):
    """slot t of the root -> (A,B), two lists of node numbers, root's side first, outermost first; and far, near"""
    P=nodes_par(nm);n=len(P)-1;col=[0]*(n+1)
    for i in range(1,n+1): col[i]=1-col[P[i]]
    far=sum(1 for i in range(1,n+1) if col[i]==1);D={}
    for t in range((far+1)//2):
        m,w=profile(P,t,1)
        if m:
            o=w[bits(m)[0]];A=[u for _,u in sorted(((o[u-1],u) for u in range(1,n+1) if col[u]==1),reverse=True)];B=[u for _,u in sorted((o[u-1],u) for u in range(1,n+1) if col[u]==0)]
            D[t]=(A,B);D[far-1-t]=(A[::-1],B[::-1])
    return D,far,n-far,P
def ok(A,B,P,t):
    o=A+B[::-1];n=len(P)-1;p={u:i for i,u in enumerate(o)}
    return sorted(o)==list(range(1,n+1)) and p[1]==t and sorted(abs(p[i]-p[P[i]]) for i in range(2,n+1))==list(range(1,n)) and all((p[i]<len(A))!=(p[P[i]]<len(A)) for i in range(2,n+1))
class Full:                                              # a full branch: line(t) for every t, far, near, parents (root 1)
    def __init__(s,far,near,P,line): s.far,s.near,s.P,s.line=far,near,P,line
def seed(nm):
    D,f,k,P=lines(nm)
    return Full(f,k,P,lambda t:D[t]) if len(D)==f else None
def join(X,C):
    """Theorem J: root of C hung on the root of X; near(C) <= far(X) <= far(C)"""
    assert C.near<=X.far<=C.far;n=len(X.P)-1;P=X.P+[1]+[x+n for x in C.P[2:]];f=X.far+C.near;up=lambda l:[u+n for u in l]
    def line(t):
        if t<X.far: A,B=X.line(t);Y,Z=C.line(X.far-1-t);return A+up(Z),B+up(Y)       # root of X has depth far(X)-1-t; that many slots behind the root of C
        A,B=line(f-1-t);return A[::-1],B[::-1]
    return Full(f,X.near+C.far,P,line)
def corV(Cs):
    """Corollary V: v with full branches C1..Ck in this order; graceful, v on 0.  Returns (order, parents)"""
    A=[1];B=[];P=[0,0];k=len(Cs)
    for i,C in enumerate(Cs):
        d=len(A)-1;n=len(P)-1;up=lambda l:[u+n for u in l];m=len(C.P)-1;P=P+[1]+[x+n for x in C.P[2:]]
        if d<C.far: Y,Z=C.line(d);A=A+up(Z);B=B+up(Y)
        else:
            assert i==k-1 and d<m;Y,Z=C.line(m-1-d) if m-1-d<C.far else (None,None)
            if Y is None: return None
            return A+up(Y)+up(Z)[::-1]+B[::-1],P          # turned round: m-1-(m-1-d) = d slots beyond the root
    return A+B[::-1],P
def graceful(o,P): n=len(P)-1;p={u:i for i,u in enumerate(o)};return sorted(o)==list(range(1,n+1)) and p[1]==0 and sorted(abs(p[i]-p[P[i]]) for i in range(2,n+1))==list(range(1,n))
if __name__=='__main__':
    m,N=sys.argv[1],int(sys.argv[2])
    if m=='count':
        print('nodes, rooted trees, full, full but for the exact middle slot, no slot at all, balanced and full')
        for n in range(1,N+1):
            l=[lines(x)[:3] for x in rooted(n)];mid=lambda D,f:set(range(f))-set(D)
            print(n,len(l),sum(len(D)==f for D,f,_ in l),sum(f%2==1 and mid(D,f)=={f//2} for D,f,_ in l),sum(not D for D,f,_ in l),sum(len(D)==f and f==k for D,f,k in l),flush=True)
    if m=='join':
        S=[s for n in range(1,N+1) for s in map(seed,rooted(n)) if s];c=bad=0
        for X in S:
            for C in S:
                if C.near<=X.far<=C.far:
                    J=join(X,C)
                    for t in range(J.far): c+=1;bad+=not ok(*J.line(t),J.P,t)
        print('full branches to %d nodes: %d; lines from Theorem J: %d, wrong: %d'%(N,len(S),c,bad))
    if m=='rand':
        r=random.Random(1);S=[s for n in range(1,10) for s in map(seed,rooted(n)) if s];c=bad=mx=0;v=vb=vm=0
        for _ in range(N):
            pool=r.sample([s for s in S if r.random()<.5 or s.far==s.near],40)
            for _ in range(120):
                X,C=r.choice(pool[-12:]),r.choice(pool[-12:])
                if C.near<=X.far<=C.far and len(X.P)+len(C.P)<1500: pool.append(join(X,C))
            for J in r.sample(pool[40:],min(5,len(pool)-40))+pool[-1:]:
                for t in {0,J.far//2,r.randrange(J.far)}: c+=1;bad+=not ok(*J.line(t),J.P,t);mx=max(mx,len(J.P)-1)
            Cs=[];d=0
            for C in sorted(pool,key=lambda C:C.far):
                if C.far>d and r.random()<.3: Cs.append(C);d+=C.near
            if len(Cs)>2:
                o=corV(Cs);v+=1;vb+=not(o and graceful(*o));vm=max(vm,len(o[1])-1)
        print('towers: %d lines, wrong %d, largest %d nodes; Corollary V: %d trees, wrong %d, largest %d nodes'%(c,bad,mx,v,vb,vm))
