import random,sys
seed,cnt,Dmax=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
random.seed(seed); out=0
while out<cnt:
    M=random.randint(1,12)
    P=list(range(1,M+1))+[random.randint(1,M) for _ in range(random.randint(0,15))]
    s=sum(P)
    # value set with gaps<=2
    V=[]; v=0
    top=random.randint(1,14)
    while True:
        v+=random.choice([1,2])
        if v>top: break
        V.append(v)
    if not V or sum(V)>s: continue
    N=V[:]; R=s-sum(V); tries=0
    while R>0 and tries<1000:
        c=random.choice(V)
        if c<=R: N.append(c); R-=c
        tries+=1
    if R: continue
    X=P+[-x for x in N]
    if len(X)>Dmax or len(X)<2: continue
    print(len(X),*X); out+=1
