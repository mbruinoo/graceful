from lat import *
L={}
for k in range(2,17):
    for d in (1,2):
        for s in (1,-1):
            B=Lam(k,d,s); L[k,d,s]=B
            D=smith(list(B.values()))
            assert len(D)==2*k-2 and [x for x in D if x!=1]==[k], (k,d,s,D)
    print('k',k,'Z^2k/Lambda = Z^2 x Z_%d, delta 1,2, both colours'%k,flush=True)
# 2c: membership of tau - V_R - sum v_u(0) in Lambda  <=>  the stated congruence
rng=random.Random(1); cnt=[0,0]
for trial in range(6000):
    n=rng.randrange(4,60); E=rand_tree(n,rng); A=adj(n,E); s=colour(n,E)
    k=rng.randrange(2,13); d=rng.choice((1,2)); c=rng.choice((1,-1))
    I=[];used=set()
    for u in rng.sample(range(n),n):
        cl=set(A[u])|{u}
        if len(A[u])==d and s[u]==c and not cl&used: I.append(u); used|=cl
    if not I: continue
    x=[rng.randrange(k) for _ in range(n)]
    for u in I: x[u]=0
    m=n-1
    V=[0]*(2*k)
    for v in range(n): V[x[v]]+=1
    for a,b in E:
        t,bt=(a,b) if s[a]==1 else (b,a); V[k+(x[t]-x[bt])%k]+=1
    tau=[0]*(2*k)
    for j in range(n): tau[j%k]+=1
    for j in range(1,n): tau[k+j%k]+=1
    w=[s[v]*len(A[v]) for v in range(n)]; ws=c*d
    lhs=sum((w[u]-ws)*x[u] for u in range(n) if u not in set(I)); S=m*(m+1)//2
    a=member(L[k,d,c],[p-q for p,q in zip(tau,V)]); b=(lhs-(1-ws)*S)%k==0
    assert a==b,(trial,n,k,d,c); cnt[a]+=1
print('2c equivalence: agreed on',sum(cnt),'cases;',cnt[1],'in the lattice,',cnt[0],'not')
