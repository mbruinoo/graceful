from engine import *; import sys
random.seed(int(sys.argv[1])); H0=int(sys.argv[3]) if len(sys.argv)>3 else 4
def hyp(X,W,l):
    if isinstance(X,E): assert X.n>=l; return
    a,b=sorted(X.kids,key=lambda t:t.n); D=b.n-a.n
    isF=lambda t:isinstance(t,E) or abs(t.kids[0].n-t.kids[1].n)>=50*W
    assert X.w<=W and (50*W<=D<=a.n/4 or (D<50*W and isF(a) and isF(b)))
    for k in(a,b):
        if isinstance(k,J): assert k.w>=4*X.w
        hyp(k,W,l)
def mk(kind,h,w,l,W,ext):
    """junction of given kind and height, parent w; the end stretches are solved to hit D exactly"""
    if h==0: return E(l+random.choice([0,random.randint(0,int(l)//10)]))
    # first branch
    if kind=='F': sub=lambda hh:mk(random.choice('FN') if hh>1 else random.choice('FN'),hh,4*w*random.choice([1,1,random.randint(1,3)]) if 4*w*3<=W else 4*w,l,W,ext)
    else: sub=lambda hh:mk('F',hh,4*w,l,W,ext)
    a=sub(h-1); 
    lo,hi=(50*W,a.n/4) if kind=='F' else (0,50*W-1)
    D=random.choice([lo,hi,lo+(hi-lo)*Q(random.randint(0,99),99)]); D=Q(int(D)+(1 if D!=int(D) and kind=='F' and D==lo else 0))
    s=random.choice([1,-1]) if kind=='N' else 1
    # sometimes the other branch is a junction resized by lengthening its end stretches
    n=a.n+s*D
    if n<l: n=a.n+D
    b=E(n)
    if random.random()<.6 and h>=2:
        for _ in range(30):
            c=sub(random.randint(1,h-1))
            if (kind=='F' and 50*W<=abs(c.n-a.n)<=min(c.n,a.n)/4) or (kind=='N' and abs(c.n-a.n)<50*W): b=c;break
    return J(w,*random.sample([a,b],2))
def info(X):
    if isinstance(X,E): return X.m,X.m,'E'
    A,B=sorted(X.kids,key=lambda t:t.n); D=B.n-A.n; w=X.w
    cS,dS,_=info(A); cB,dB,kB=info(B)
    kind='F' if D>=50*Wg else 'N'
    if kind=='F':
        assert D<=A.n/4; c,d=w+cS,dS
    else:
        assert kB in'EF' and info(A)[2] in 'EF'
        if kB=='E': al=be=B.m
        else: al=max(Q(0),cB-B.w+B.m); be=dB+B.m
        c=w+max(cS,w+be-D); d=max(dS,al-D)
    assert max(c,d)<=5*Wg-Q(12,10)*w
    P=pos(X,Q(0)); gaps=[(p[1],q[0]) for p,q in zip(P,P[1:])]
    assert P[0][0]<=c and P[-1][1]>=X.n-d,(kind,'ends')
    for a,b in gaps:
        if a>=X.n-d or b<=c: continue
        assert kind=='N' and abs(a-X.n/2)<=7*Wg and abs(b-X.n/2)<=7*Wg,(kind,'gap',float((a-X.n/2)/Wg),float((b-X.n/2)/Wg))
        holes.append(float((b-a)/Wg))
    cnt[kind]=cnt.get(kind,0)+1
    return c,d,kind
holes=[];cnt={};tot=0;least=10**99;deep=0;three=0
for it in range(int(sys.argv[2])):
    H=random.randint(1,H0); e=random.choice([1,5]); wmin=2**H*(400*e+1500); W=Q(wmin*4**(H-1)*random.choice([1,3])); l=400*W
    try: T=mk(random.choice('FN'),H,Q(wmin),l,W,None)
    except RecursionError: continue
    def pw(N): return [N.w]+sum((pw(k) for k in N.kids if isinstance(k,J)),[]) 
    if max(pw(T))>W: skip=globals().get('skip',0)+1; continue
    Wg=W; mu=min(pw(T))/20; setm(T,mu); hyp(T,W,l); info(T)
    P=pos(T,Q(0))
    for _ in range(8):
        a,b=random.choice(P); z=random.choice([a,b,a+(b-a)*Q(random.randint(0,999),1000)])
        L=build(T,z); r=verify(L,mu,z,T.n); assert r is None,r
        assert len(L.o)<5*2**H
        q,bad=real(L,e); assert not bad; least=min(least,q); tot+=1
print('skipped',globals().get('skip',0),'junctions tested F/N',cnt,'largest hole/W',max(holes or [0]),'built',tot,'least free place',least)
