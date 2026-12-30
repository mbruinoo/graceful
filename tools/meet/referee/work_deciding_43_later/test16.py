from engine import *; import sys
random.seed(int(sys.argv[1])); MODE.update(Mfac=Q(14,10),mid=True,high=False,extra15=False)
half=lambda s:s//random.choice([2,2,2,3,8,1000])
def marked(X,k,Ss,lev):              # put k lopsided junctions on X; Ss = running largest allowed S
    for _ in range(k):
        s=min(Ss,smax); 
        if s<l: return X,Ss
        X=J(0,E(s),X,marked=True); Ss=half(s)
    return X,Ss
def core(top):
    n=l0*random.choice([1,1,2,50])
    if random.random()<.35: return E(n)
    r=random.choice([1,Q(29,10),Q(101,100),Q(2),1+Q(smax,n),1+2*Q(smax,n),Q(random.randint(100,290),100)])
    return J(0,E(n),E(int(n*r)))
def grow(target):
    """a stack whose size may be tuned so that it balances target: lengthen its unmarked ends"""
def ht(X): return 0 if isinstance(X,E) else 1+max(map(ht,X.kids))
def setw(X,w,f):
    if isinstance(X,J):
        X.w=Q(w)
        for k in X.kids: setw(k,w*f(),f)
        X.n=X.kids[0].n+X.kids[1].n+X.w
def smin(X): return min([10**99]+([X.kids[0].n] if isinstance(X,J) and X.marked else [])+([smin(k) for k in X.kids] if isinstance(X,J) else []))
def allw(X): return [] if isinstance(X,E) else [X.w]+sum((allw(k) for k in X.kids),[])
def hyp(X,cap):
    if isinstance(X,E): assert X.n>=l; return
    a,b=X.kids
    if X.marked: assert l<=a.n<=min(smax,cap) and cls(b); hyp(b,10**99); assert all(2*a.n<=s for s in nested(b))
    else:
        assert max(a.n,b.n)<=Q(29,10)*min(a.n,b.n),'2.9'; hyp(a,10**99);hyp(b,10**99)
    for k in(a,b):
        if isinstance(k,J): assert k.w>=8*X.w
def nested(X): return [] if isinstance(X,E) else ([X.kids[0].n] if X.marked else [])+nested(X.kids[0])+nested(X.kids[1])
def stack(X):
    while isinstance(X,J) and X.marked: X=X.kids[1]
    return isinstance(X,E) or all(isinstance(k,E) for k in X.kids)
def cls(X):
    while isinstance(X,J) and X.marked: X=X.kids[1]
    return stack(X) or all(stack(k) for k in X.kids)
def one():
    kind=random.choice(['stack','bal','bal','bal2'])
    a,sa=marked(core(0),random.randint(0,2),smax,0)
    if kind=='stack': return marked(a,random.randint(1,2),sa,0)[0]
    b,sb=marked(core(0),random.randint(0,2),smax,0)
    if random.random()<.5:                         # force the balanced core near a chosen ratio, by an unmarked end
        n=int(a.n*random.choice([1,Q(289,100),1+Q(smax,a.n)])); b,sb=E(max(n,l0)),2*smax
    N=J(0,a,b); N,s=marked(N,random.randint(1,2),half(min(sa,sb,smax)) if random.random()<.5 and (nested(a) or nested(b)) else min(sa,sb,smax),0)
    if kind=='bal2':
        c=E(max(int(N.n*random.choice([1,Q(1,2),2])),l0)); N=J(0,N,c)
    return N
def heads(X,out,inbig):
    if isinstance(X,E): return
    if not inbig: out.append(X)
    heads(X.kids[0],out,inbig and False or X.marked and False); heads(X.kids[1],out,X.marked or inbig)
tot=0;least=10**99;ls=lb=0;bad2=0;ups=0;tops=0;skip=0;wT=0
TOP=len(sys.argv)>3
for it in range(int(sys.argv[2])):
    e=random.choice([1,5]);Hs=8
    H=random.choice([4,5,6]); wmin=2**(H+1)*(400*e+1500); W=wmin*8**(H-1); l=100*8**H*W; l0=l*(300 if TOP else 100)*8**H; smax=l0//((300 if TOP else 100)*8**H)*random.choice([1])
    big=random.choice([1,1,40]); l0*=big; smax*=big
    Ts=[]
    for _ in range(3 if TOP else 1):
        for _ in range(50):
            T=one()
            f=lambda:8
            setw(T,wmin,f)
            if ht(T)<=H and max(allw(T))<=W:
                try: hyp(T,10**99); break
                except AssertionError as x:
                    if str(x)!='2.9': raise
        else: T=None
        Ts.append(T)
    if None in Ts: skip+=1; continue
    mu=Q(wmin,20)
    for T in Ts:
        setm(T,mu); hd=[]; heads(T,hd,False)
        for X in hd:
            if not X.marked: continue
            lost=X.n-size(pos(X,Q(0))); Sst=smax
            if stack(X): ls=max(ls,float(lost/Sst))
            else: lb=max(lb,float(lost/Sst))
            assert lost<=80*Sst
        P=pos(T,Q(0)); assert T.n-size(P)<=8**H*81*smax
        z0=random.sample(P,min(5,len(P)))
        for a,b in z0:
            for z in(a,b,(a+b)/2):
                L=build(T,z); r=verify(L,mu,z,T.n); assert r is None,r
                assert len(L.o)<5*2**H; q,bad=real(L,e); assert not bad; least=min(least,q); tot+=1
        # each row on its own, at its own ends (both ways of laying S)
        for nm,Z,f in rows(T,Q(0)):
            for a,b in Z[:1]+Z[-1:]:
                for z in(a,b): assert verify(f(z),mu,z,T.n) is None; tot+=1; ups+=nm=='upside'
    if TOP:
        Ts.sort(key=lambda t:t.n); P,F2,F3=Ts
        G=inter(inter(pos(P,Q(0)),refl(free(F2,Q(0)),P.n)),refl(free(F3,Q(0)),F3.n)); assert G and P.n-size(G)<=Q(82,100)*l0
        wT=max(wT,float(1-size(G)/P.n))
        for a,b in random.sample(G,min(4,len(G))):
            for t in(a,b):
                L=topnode(build(P,t),mkfree(F2,P.n-t),mkfree(F3,F3.n-t)); r=verify(L,mu,None,P.n+F2.n+F3.n); assert r is None,r
                q,bad=real(L,e); assert not bad; least=min(least,q); tops+=1
print('built',tot,'upside-down',ups,'skipped',skip,'lost/S*: stacks',ls,'over balanced',lb,'(bound 80); top nodes',tops,'worst bad share',wT,'least free place',least)
