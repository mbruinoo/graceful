#!/usr/bin/env python3
"""Referee B of src/e2e. attack.py TABLE (output of `alpha 12`). Shares no code with src/e2e.
A line = (labels, parent list, f): labels 0..n-1 of nodes 0..n-1, node 0 the root, f = size of the root's side, root's side low.
Everything counted is checked by chk() from the definition, on the tree given by its parent list."""
import sys, random
from collections import defaultdict, Counter
def par(nm):
    st=[];p=[]
    for c in nm:
        if c=='(': p.append(st[-1] if st else -1); st.append(len(p)-1)
        else: st.pop()
    return p
def canon(P):
    ch=defaultdict(list)
    for i,p in enumerate(P):
        if p>=0: ch[p].append(i)
    s={}
    for i in range(len(P)-1,-1,-1): s[i]='('+''.join(sorted(s[c] for c in ch[i]))+')'
    return s[0]
def chk(L,P,throat=None):
    n=len(P); assert len(L)==n and P[0]==-1 and all(0<=P[i]<i for i in range(1,n)),'not a tree'
    assert sorted(L)==list(range(n)),'labels'
    assert sorted(abs(L[i]-L[P[i]]) for i in range(1,n))==list(range(1,n)),'lengths'
    if throat is not None: assert all((L[i]<throat)!=(L[P[i]]<throat) for i in range(1,n)),'throat'
    global N; N+=1
N=0
io=lambda L,f: [f-1-x if x<f else len(L)-1+f-x for x in L]           # inside out
def join(LX,PX,fX,LC,PC,fC,at=0):
    """C, turned over left-right, into the throat of X; bridge from X's node `at` to C's root. No choice of slot is made here: the caller answers for it."""
    m=len(LC); L=[x if x<fX else x+m for x in LX]+[fX+m-1-x for x in LC]
    return L, PX+[at]+[p+len(PX) for p in PC[1:]]
class Tab: pass
def load(fn):
    T={}
    for l in open(fn):
        a=l.split(); t=Tab(); t.nm=a[0]; t.n=int(a[1]); t.far=int(a[2]); t.near=t.n-t.far; t.S={}
        for w in a[4:]:
            s,x=w.split(':'); t.S[int(s)]=list(map(int,x.split(',')))
        t.P=par(t.nm); t.full=len(t.S)==t.far
        for s,L in t.S.items():
            chk(L,t.P,t.far if t.n>1 else None); assert L[0]==s
            M=io(L,t.far); chk(M,t.P,t.far if t.n>1 else None); assert M[0]==t.far-1-s and t.far-1-s in t.S
        T[t.nm]=t
    return T
class F:                                                      # a branch with a line for every slot
    def __init__(s,P,far,line): s.P,s.far,s.n,s.line=P,far,len(P),line; s.near=s.n-far
def ruleline(X,C,d,second):
    """Hang C on root of X, both roots at common value d. first: X inside out, C in. second: C with c at depth d outside, X in."""
    nX=len(X.P)
    if not second:
        L,P=join(X.line(X.far-1-d),X.P,X.far,C.line(d),C.P,C.far); return L,P,X.far-1-d
    M,_=join(C.line(C.far-1-d),C.P,C.far,X.line(d),X.P,X.far)      # C outside: c low; X flipped inside
    n=len(M); M=[n-1-x for x in M]                                 # root b's side low
    L=M[C.n:]+M[:C.n]; P=X.P+[0]+[p+nX for p in C.P[1:]]
    return L,P,C.near+d
def seed(t): return F(t.P,t.far,lambda s:t.S[s])
def J(X,C):
    f,k=X.far,C.near; assert k<=f<=C.far
    def line(t):
        if t<f: L,P,s=ruleline(X,C,f-1-t,False)
        else: L,P,s=ruleline(X,C,t-k,True)
        assert s==t==L[0]; return L
    return F(X.P+[0]+[p+X.n for p in C.P[1:]],f+k,line)
def V(Cs):
    """Corollary V, any order; None if the sizes do not fit. Returns labels, parents."""
    L=[0];P=[-1];f=1
    for i,C in enumerate(Cs):
        t=f-1; last=i==len(Cs)-1
        if t<C.far: LC=C.line(t)
        elif last and C.near<=t<C.n: LC=[C.n-1-x for x in C.line(C.n-1-t)]
        else: return None
        L,P=join(L,P,f,LC,C.P,C.far); f+=C.near
    return L,P
def zero_ok(P):
    """exhaustive: is there any graceful labelling with node 0 on label 0?"""
    n=len(P); adj=[[] for _ in P]
    for i in range(1,n): adj[i].append(P[i]); adj[P[i]].append(i)
    lab=[-1]*n; lab[0]=0
    order=list(range(1,n)); usedL=[False]*n; usedL[0]=True; usedE=[False]*n
    def go(i):
        if i==n: return True
        p=lab[P[i]]
        for x in range(n-1,-1,-1):
            e=abs(x-p)
            if usedL[x] or usedE[e] or e==0: continue
            usedL[x]=usedE[e]=True; lab[i]=x
            if go(i+1): return True
            usedL[x]=usedE[e]=False
        return False
    return go(1)
def orders(M):
    if not M: yield (); return
    for nm in {t.nm for t in M}:
        i=[t.nm for t in M].index(nm)
        for r in orders(M[:i]+M[i+1:]): yield (M[i],)+r
def main():
    global N
    T=load(sys.argv[1]); A=sorted(T.values(),key=lambda t:(t.n,t.nm)); NM=max(t.n for t in A)
    print('table: %d rooted trees with a throat line, %d lines and their inside-outs checked'%(len(A),N)); N=0
    # 1. joining rule at the ROOT for arbitrary (not full) pairs against the exact sets; Theorem J; violations
    miss=Counter(); jn=0; viol=defaultdict(Counter); small={}
    for X in A:
        for C in A:
            if X.n+C.n>NM: continue
            nm=canon(X.P+[0]+[p+X.n for p in C.P[1:]]); Z=T.get(nm); I=set(X.S)&set(C.S); R=set(); x,c=seed(X),seed(C)
            for d in I:
                for second in (0,1):
                    L,P,s=ruleline(x,c,d,second); assert L[0]==s; chk(L,P,X.far+C.near); R.add(s)
            assert R<=(set(Z.S) if Z else set())
            miss['rule finds all' if Z and R==set(Z.S) else 'rule misses some' if Z else 'no line at all']+=1
            if X.full and C.full:
                a,b,k=X.far,C.far,C.near
                kind=('near(C)-far(X)=%d'%max(0,k-a),'far(X)-far(C)=%d'%max(0,a-b))
                r=len(R)==a+k; e=bool(Z and Z.full)
                viol[kind]['rule full' if r else 'full, rule short' if e else 'NOT FULL']+=1
                if not e and (kind not in small or X.n+C.n<small[kind][4]): small[kind]=(X.nm,C.nm,Z and sorted(Z.S),a+k,X.n+C.n)
                if k<=a<=b: assert r and e; jn+=1
    print('root joins, all pairs with at most %d nodes together:'%NM,dict(miss),'; Theorem J pairs %d, all full; lines checked %d'%(jn,N)); N=0
    print('both full, by how much each inequality is violated (0 0 = Theorem J):')
    for k in sorted(viol): print('  ',k,dict(viol[k]), 'smallest not full: X=%s C=%s slots %s of %d, %d nodes'%small[k] if k in small else '')
    # 2. joining at ANY node of X (depth of that node), every stored line: the general joining rule
    B=[t for t in A if t.n<=6]; cnt=0
    for X in B:
        for LX in X.S.values():
            for q in range(X.n):
                for C in B:
                    for LC in C.S.values():
                        if X.n==1: low,d=True,0
                        else: low=LX[q]<X.far; d=X.far-1-LX[q] if low else LX[q]-X.far
                        if d!=LC[0]:
                            continue
                        if low: L,P=join(LX,X.P,X.far,LC,C.P,C.far,q); th=X.far+C.near
                        else:
                            m=C.n; L=[x if x<X.far else x+m for x in LX]+[X.far+x for x in LC]; P=X.P+[q]+[p+X.n for p in C.P[1:]]; th=X.far+C.far
                        chk(L,P,th); cnt+=1
    print('joins at any node, both parts to 6 nodes: %d'%cnt); N=0
    # 3. Corollary V: every multiset of full branches, every order, total <= VM nodes; and compare with the truth
    VM=11; full=[t for t in A if t.full]; tot=ok=0; truth=Counter(); bdry=Counter(); hole=Counter()
    def msets(left,i):
        yield []
        for j in range(i,len(full)):
            if full[j].n<=left:
                for r in msets(left-full[j].n,j): yield [full[j]]+r
    for M in msets(VM-1,0):
        if not M: continue
        tot+=1; got=False
        for o in orders(M):
            r=V([seed(t) for t in o])
            if r:
                chk(*r); assert r[0][0]==0; got=True
                t=0
                for i,C in enumerate(o):
                    if i==len(o)-1:
                        if t==C.n-1: bdry['last: t=|C|-1']+=1
                        if t==C.near and t>=C.far: bdry['last: t=near, other end']+=1
                    if t==C.far-1: bdry['t=far-1']+=1
                    t+=C.near
        ok+=got
        P=[-1]
        for C in M: P=P+[0]+[p+len(P) for p in C.P[1:]]
        if not got: 
            z=zero_ok(P) if len(P)<=9 else None; truth[z]+=1
            if z is False: print('   sizes do not fit and v cannot be on 0 at all:',canon(P))
    print('Corollary V: %d multisets of full branches with v to %d nodes, %d have an order that fits; lines %d; boundary cases %s'%(tot,VM,ok,N,dict(bdry)))
    print('   no order fits, to 9 nodes: v on 0 exists (True) or not (False); None = not searched:',dict(truth)); N=0
    # 4. stars and paths of any size, by formula, and towers
    def star_c(l): return F([-1]+[0]*l,1,lambda t:[0]+list(range(1,l+1)))                    # root = centre
    def star_l(l):                                                                        # root = a leaf of a star with l+1 leaves
        return F([-1,0]+[1]*l,l+1,lambda t:[t,l+1]+[x for x in range(l+1) if x!=t])
    rnd=random.Random(7); mx=0; tw=0; vt=0; vm=0
    for rep in range(400):
        pool=[seed(t) for t in rnd.sample(full,40)]+[star_c(rnd.randrange(0,9)) for _ in range(4)]+[star_l(rnd.randrange(0,40)) for _ in range(10)]
        for _ in range(60):
            X=rnd.choice(pool); G=[C for C in pool if C.near<=X.far<=C.far and X.n+C.n<4000]
            if not G: continue
            # adversarial: prefer equality at the boundary
            G.sort(key=lambda C:(min(X.far-C.near,C.far-X.far),rnd.random())); pool.append(J(X,G[0] if rnd.random()<.6 else rnd.choice(G)))
        big=sorted(pool,key=lambda F:-F.n)[:2]+rnd.sample(pool,3)
        for Z in big:
            for t in {0,Z.far-1,Z.far//2,(Z.far-1)//2,rnd.randrange(Z.far)}:
                L=Z.line(t); assert L[0]==t; chk(L,Z.P,Z.far if Z.n>1 else None); tw+=1; mx=max(mx,Z.n)
        o=[];t=0
        for _ in range(12):
            G=[C for C in pool if t<C.far and t+C.near<=5000]
            if not G: break
            G.sort(key=lambda C:C.far-t); C=G[0] if rnd.random()<.6 else rnd.choice(G[:10]); o.append(C); t+=C.near
        G=[C for C in pool if t<C.n and (t<C.far or t>=C.near)]
        if G:
            G.sort(key=lambda C:C.n-t); o.append(G[0])
        r=V(o)
        assert r; chk(*r); assert r[0][0]==0; vt+=1; vm=max(vm,len(r[1]))
    print('towers (equality preferred): %d lines, largest %d nodes; Corollary V: %d trees, largest %d nodes; none wrong'%(tw,mx,vt,vm))
main()
