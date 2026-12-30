from engine import *; import sys
random.seed(int(sys.argv[1])); MODE['mid']=True; MODE['shapes3']=False
def tree(h,W,l,big):
    if h==0: return E(random.randint(l,l+l//2)*big)
    a=tree(h-1,W,l,big)
    b=E(int(a.n*random.choice([1,Q(29,10),Q(10,29),Q(17,10)]))) if random.random()<.5 else tree(h-1,W,l,big)
    if b.n<l or max(a.n,b.n)>Q(29,10)*min(a.n,b.n): b=E(a.n)
    return J(W//8**(h-1),a,b)
tot=0;least=10**99;good=1
for it in range(int(sys.argv[2])):
    H=H0=random.randint(1,4); e=random.choice([1,5]); wmin=2**(H+1)*(320*e+1200); w=wmin*8**(H-1); l=100*8**H*w
    N=[tree(random.randint(0,H),w,l,random.choice([1,1,3,10**6])) for _ in range(3)]
    def hyp(X):
        if isinstance(X,E): assert X.n>=l; return
        a,b=X.kids; assert max(a.n,b.n)<=Q(29,10)*min(a.n,b.n) and wmin<=X.w<=w
        for k in(a,b):
            if isinstance(k,J): assert k.w>=8*X.w
            hyp(k)
    for n in N: hyp(n)
    def pw(N): return [N.w]+sum((pw(k) for k in N.kids),[]) if isinstance(N,J) else []
    ws=sum((pw(n) for n in N),[]); mu=Q(min(ws) if ws else w)/20
    for n in N: setm(n,mu)
    N.sort(key=lambda t:t.n); P,F2,F3=N; 
    if random.random()<.5:F2,F3=F3,F2
    G=inter(inter(pos(P,Q(0)),refl(free(F2,Q(0)),P.n)),refl(free(F3,Q(0)),F3.n))
    frac=size(G)/P.n; good=min(good,float(frac)); assert P.n-size(G)<=Q(24,100)*l
    for _ in range(8):
        a,b=random.choice(G); t=random.choice([a,b,(a+b)/2])
        L=topnode(build(P,t),mkfree(F2,P.n-t),mkfree(F3,F3.n-t)); r=verify(L,mu,None,P.n+F2.n+F3.n); assert r is None,r
        assert len(L.o)<=Q(21,2)*2**H-5; q,bad=real(L,e); assert not bad; least=min(least,q); tot+=1
print('top node built',tot,'least good share',good,'least free place',least)
