import random,time,math
from attack import *
T0=time.time(); rng=random.Random(5)
kinds=['star','path','random','spider2','stars','broom','binary']
# point 2: rounds, U bound, pieces; random scale-mixed counts, many sizes
best=dict(rounds=0,Ufrac=0,S0big=None); n2=0
while time.time()-T0<60:
    N=rng.choice([3,5,8,12,20,40,100,400,1500]); kind=rng.choice(kinds); par=tree(N,kind,rng)
    base=rng.choice([1.3,2,4,30,1000]); 
    lv=[int(base**rng.uniform(0,min(60,200/math.log2(base+1)))) for _ in range(N)]
    if rng.random()<.5: lv=[int(base**(min(N-v,60)) ) if rng.random()<.7 else 0 for v in range(N)]
    ch=[0]*N
    for v in range(1,N): ch[par[v]]+=1
    lv=[max(c,0 if ch[v] else 1) for v,c in enumerate(lv)]
    L=sum(lv); n=N+L; lg=math.log2(n); n2+=1
    if N<=lg: continue
    X=N**.5; E=(N/lg)**.5
    U,C,om,r,bn,bl=cut(par,lv,X,E); nU=sum(U)
    assert r<=lg+1 and bn<=N/X+1e-9 and bl<=E*r+1e-9 and nU<=N/X+E*(lg+1)+1e-9
    for p in pieces_of(par,U):
        assert len(p)<=X and sum(lv[x] for x,_ in p)<=om+1e-9
    assert om<=2*C/E+1e-9
    best['rounds']=max(best['rounds'],r); best['Ufrac']=max(best['Ufrac'],nU/(N/X+E*(lg+1)))
    if nU==N and best['S0big'] is None: best['S0big']=(N,round(lg,1),kind)
print('point2 cases',n2,best,flush=True)
# point 1: hill climb on leaf counts to maximise crossing matches / omega
for key in ('cross','diff_leaf','ident'):
    top=0; t1=time.time(); ev=0
    while time.time()-t1<28:
        N=rng.choice([20,40,80]); par=tree(N,rng.choice(kinds),rng)
        lv=[rng.choice([0,1,1,5,20,100]) for _ in range(N)]
        def fix(lv):
            ch=[0]*N
            for v in range(1,N): ch[par[v]]+=1
            return [max(c,0 if ch[v] else 1) for v,c in enumerate(lv)]
        lv=fix(lv)
        def sc(l):
            r=run(par,l,'normal',1,number=False); return r.get(key,0) if r.get('om',0)>0 and not r.get('S0') else 0
        cur=sc(lv)
        for it in range(40):
            l2=lv[:]
            for _ in range(rng.randint(1,4)): l2[rng.randrange(N)]=rng.choice([0,1,2,5,20,100,400])
            l2=fix(l2); s=sc(l2); ev+=1
            if s>=cur: lv,cur=l2,s
        top=max(top,cur)
    print(key,'max found /omega',round(top,3),'evals',ev,flush=True)
