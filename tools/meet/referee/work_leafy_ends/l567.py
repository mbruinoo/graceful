import random
from itertools import accumulate
rng=random.Random(5)
def rows(spec):  # [(e,side)] total e=-1; Lemma 6, literal
    a=(-sum(e*s for e,s in spec))%2   # makes total even
    a=[x for x in (0,1) if (sum(e*s for e,s in spec)+x*-1)%2==0][0]
    br=[i for i,(e,s) in enumerate(spec) if e>0];ends=[i for i,(e,s) in enumerate(spec) if e<0]
    zero=[i for i,(e,s) in enumerate(spec) if e==0]
    last=ends[-1];small=ends[:-1];used=set();R={}
    def take(start,par):
        r=start
        while r<2 or r%2!=par or r in used: r+=1
        used.add(r);return r
    for i in small: R[i]=take(2,(spec[i][1]+a)%2)
    B=1000
    for i in br: R[i]=take(B,(spec[i][1]+a)%2);B=R[i]+200
    moves=0
    while True:
        rl=sum(spec[i][0]*R[i] for i in br)-sum(R[i] for i in small)
        if rl not in used: break
        j=small[moves%len(small)];used.discard(R[j]);R[j]=take(R[j]+2,R[j]%2);moves+=1;assert moves<200
    assert rl>=2 and rl%2==(spec[last][1]+a)%2;R[last]=rl;used.add(rl)
    for i in zero: R[i]=take(2,(spec[i][1]+a)%2)
    assert len(set(R.values()))==len(spec) and sum(spec[i][0]*R[i] for i in R)==0
    return [R[i] for i in range(len(spec))],moves
def lemma7(spec,R):
    w=3**30+0; w=3**31;q=w//2
    M=max(R)+3;r=[0]*M
    for (e,s),x in zip(spec,R): r[x]=e
    eps=list(accumulate(r));v=[1+e for e in eps]
    assert v[0]==v[1]==1 and sum(v)==0 and v[M-1]==0 and eps[-1]==-1
    C=max(map(abs,eps))+max(map(abs,r))+2
    d=[C+((v[i]-C)%2) for i in range(M)];d[0]=1;d[M-1]=0
    S=sum(a*b for a,b in zip(v,d));assert S%2==0
    j=min(i for i in range(M) if v[i]<0)
    if S>0:
        k=(S+2*(-v[j])-1)//(2*-v[j]);d[j]+=2*k;S+=2*k*v[j]
    d[1]+=-S;assert sum(a*b for a,b in zip(v,d))==0
    D=[w+x for x in d];Dm=w-1;X=q;prevW=None
    W=[];o=[]
    for i in range(M+1):
        Di_1=Dm if i==0 else D[i-1]
        if i<M:
            assert (Di_1+D[i]-r[i])%2==0;W.append((Di_1+D[i]-r[i])//2)
        else: W.append(w)
        em=0 if i==0 else eps[i-1]
        assert (Di_1+em)%2==0;o.append((Di_1+em)//2)
    assert W[0]==w and o[0]==q and o[M]==q and W[M]==D[M-1]==w
    for i in range(M):
        X+=W[i]*(W[i]-1)//2+W[i+1]*(W[i+1]-1)//2+r[i]*o[i]-D[i]*o[i]-D[i]*(D[i]-1)//2
        assert o[i+1]==o[i]+D[i]-W[i]
        assert D[i]>=w and o[i]>=q and W[i]-(o[i]-q)>=w and W[i+1]>=w
        # law, and that X stays a bounded multiple of w
        assert abs(X)<=(M*C*50)*w,(i,X/w)
    assert X==0
    return max(d)
n=0;mm=0
for t in range(20000):
    nb=rng.choice((1,1,1,2,3,4))
    br=[rng.choice((1,1,2,3,5,9)) for _ in range(nb)]
    spec=[(e,rng.randint(0,1)) for e in br]+[(-1,rng.randint(0,1)) for _ in range(sum(br)+1)]+[(0,rng.randint(0,1)) for _ in range(rng.choice((0,0,1,3)))]
    rng.shuffle(spec)
    R,m=rows(spec);mm=max(mm,m)
    if max(R)<8000: lemma7(spec,R);n+=1
print('lemma 6 ok 20000, lemma 7 ok',n,'max moves',mm)
# Lemma 5 law on random D, r (no conditions beyond parity), both starts
for t in range(20000):
    w=rng.choice((9,27,81,243));q=w//2;M=rng.randint(1,9);fan=rng.randint(0,1)
    r=[rng.choice((-1,0,0,1,2)) for _ in range(M)];Dm=w-fan;eps=fan-1
    D=[];prev=Dm
    for i in range(M):
        d=prev+r[i]+2*rng.randint(-4,4)
        if i==0: d=2*w+r[0]-Dm
        if i==M-1:
            d=w
            if (prev+d-r[i])%2: r[i]+=1
        D.append(d);prev=d
    X=q if fan else 0;prev=Dm;e=eps;law=0
    for i in range(M):
        W=(prev+D[i]-r[i])//2;Wn=(D[i]+(D[i+1]-r[i+1]))//2 if i+1<M else w
        o=(prev+e)//2;e+=r[i];on=(D[i]+e)//2
        X+=W*(W-1)//2+Wn*(Wn-1)//2+r[i]*o-D[i]*o-D[i]*(D[i]-1)//2
        law+=(1+e)*D[i];prev=D[i]
    cnt=globals().get('cnt',0)+((e==-1) and (Dm+D[0]-r[0])//2==w)
    if e==-1 and (M>1 or (2*w+r[0]-Dm if False else True)) and (Dm+D[0]-r[0])//2==w: assert -2*X==law,(w,fan,r,D,X,law)
print('lemma 5 ok')
print('law cases checked',cnt)
