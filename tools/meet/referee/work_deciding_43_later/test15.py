from engine import *; import sys
random.seed(int(sys.argv[1])); MODE.update(Mfac=None,extra15=True)
tot=0;least=10**99;bmax=0;top=0
def lop(w,v,l):
    S=l*random.choice([1,random.randint(1,1000)]); Ymin=4*S+12*v
    k=random.choice([0,0,1,2])
    # S+5v <= X-Y <= Y-2S-6v and Y>=4S+12v
    Y=max(Ymin,3*S+11*v)*(1 if k==0 else random.choice([2,1000,10**9]))
    lo,hi=S+5*v,Y-2*S-6*v
    D=random.choice([lo,hi,lo+(hi-lo)*random.randint(0,1000)//1000])
    N=J(w,E(S),J(v,E(Y+D),E(Y)),marked=True); return N
for it in range(int(sys.argv[2])):
    e=random.choice([1,5]); H=random.choice([2,3]); wmin=2**H*(320*e+1200)
    up=8 if H==3 else 1
    w=wmin*up; v=8*w*random.choice([1,1,3,10**4]); W=v; l=100*8**H*W
    N=lop(w,v,l); X,Y=N.kids[1].kids; S=N.kids[0]; B=N.kids[1]
    mu=Q(wmin,20)
    if H==2: T=N; setm(T,mu)
    else:
        T=J(wmin,N,E(int(N.n*random.choice([1,Q(2),Q(1,2)])))); setm(T,mu)
    P=pos(N,Q(0)); miss=N.n-size(P); assert miss<=16*v; bmax=max(bmax,float(miss/v))
    enc=[(0,4*v),(B.n-S.n-2*v,B.n-S.n+v),(B.n-3*v,B.n+4*v),(N.n-2*v,N.n)]
    cur=Q(0)
    for a,b in P+[(N.n,N.n)]:
        if a>cur: assert any(c<=cur and a<=d for c,d in enc),(float((cur-B.n)/v),float((a-B.n)/v))
        cur=max(cur,b)
    P=pos(T,Q(0))
    for a,b in random.sample(P,min(6,len(P))):
        for z in (a,b,(a+b)/2):
            L=build(T,z); r=verify(L,mu,z,T.n); assert r is None,r
            assert len(L.o)<4*2**H; q,bad=real(L,e); assert not bad; least=min(least,q);tot+=1
    # every row of N by itself at its ends
    if H==2:
        for nm,Z,f in rows(N,Q(0)):
            for a,b in Z:
                for z in(a,b): assert verify(f(z),mu,z,N.n) is None; tot+=1
print('built',tot,'max missed/v',bmax,'(bound 16) least free place',least)
