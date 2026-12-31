# Referee A: own program for src/blurred/DISTINCT.md, written from the text. python3 check.py
import random, math, sys
from collections import Counter

def tree(kind,n,rng):
    if kind=='path': return [-1]+list(range(n-1))
    if kind=='star': return [-1]+[0]*(n-1)
    if kind=='recursive': return [-1]+[rng.randrange(i) for i in range(1,n)]
    if kind=='hubs': return [-1]+[rng.randrange(i) if i<6 else (rng.randrange(5) if rng.random()<.5 else rng.randrange(max(5,i-20),i)) for i in range(1,n)]
    if kind=='broom': return [-1]+[i-1 if i<n//2 else n//2-1 for i in range(1,n)]

def split(par,h,kstar,closure=True):
    n=len(par); size=[1]*n; S={0}
    for v in range(n-1,0,-1):
        if size[v]>h: S.add(v)          # parents have smaller index
        else: size[par[v]]+=size[v]
    dep=[0]*n
    for v in range(1,n): dep[v]=dep[par[v]]+1
    def close(A):
        below=[0]*n   # number of child subtrees containing an element of A
        has=[v in A for v in range(n)]
        for v in range(n-1,0,-1):
            if has[v]: has[par[v]]=True; below[par[v]]+=1
        return A|{v for v in range(n) if below[v]>=2}
    S0=len(S)
    if closure: S=close(S)
    top=[-1]*n; depth=[0]*n
    for v in range(1,n):
        if v in S: continue
        if par[v] in S: top[v]=v
        else: top[v]=top[par[v]]; depth[v]=depth[par[v]]+1
    hung=Counter(par[v] for v in range(n) if v not in S and top[v]==v)
    H={u for u in S if hung[u]>=kstar}
    if closure and H: H=close(H); assert H<=S
    tails={}
    for v in S:
        p=par[v]
        if p>=0 and p not in S: tails.setdefault(top[p],[]).append(p)
    if closure:
        assert all(len(t)<=1 for t in tails.values()), "two hubs below a piece"
        assert len(S)<=2*S0
        for u in S-H: assert sum(1 for v in H if par[v]==u)<=1
    assert all(c<=h for c in Counter(t for t in top if t>=0).values())
    return S,H,top,depth,{p for t in tails.values() for p in t}

def window_checks():
    bad=0; cases=0; worstE=0
    for m in range(3,61):
        for K in range(0,8):
            w=2*K+1
            if w>m: continue
            E={a for a in range(m) if a<K or a>m-1-K or abs(m-1-2*a)<=K}
            worstE=max(worstE,len(E)/(2*w))
            B=5
            for d in range(1,m*B):
                for eps in (1,-1):
                    As=set()
                    for a in range(m):
                        if a in E or (1 if a<(m-1)/2 else -1)!=eps: continue
                        for r in range(B):
                            x=a*B+r+eps*d
                            if 0<=x<m*B and abs(x//B-(m-1-a))<=K: As.add(a)
                    cases+=1
                    if len(As)>K+1: bad+=1
    print("R(d) block count: cases",cases,"exceptions",bad,"; max |E|/2w",worstE)

def deal_checks(rng):
    worst=0
    for trial in range(200):
        g=rng.randrange(5,40); B=g*rng.randrange(1,6); m=rng.randrange(2,8); Z_H=rng.randrange(1,g); Z=Z_H+rng.randrange(0,30)
        ell=rng.sample(range(Z_H),min(Z_H,rng.randrange(1,6)))
        pi={}
        for t in range(m*B//g):
            l=rng.choice(ell); lo=Z+t*g
            for d in range(lo,lo+g):
                if d+l<lo+g: pi[d]=d+l
        assert len(set(pi.values()))==len(pi)
        for y in range(Z_H,Z+m*B):
            for eps in (1,-1):
                c=sum(1 for d,p in pi.items() if d>=Z_H and p==y+eps*d)
                if eps==1: assert c==0
                worst=max(worst,c)
    print("(star): max linked pairs per (y,eps):",worst)

def bias(rng):
    # literal F3 / F4: mean of the sum, exact (independent case)
    q=0.5; B=10**4; Z_H=3000
    print("F3 bias q^3 Z_H=%.1f against sqrt(q^3 B ln n)=%.1f  (Z_H>sqrt(B ln n/q^3): not the regime of the theorems)"%(q**3*Z_H, math.sqrt(q**3*B*14)))
    # F4 with J arbitrary: y+eps*d below 0 for both; X is 0 there, so each term is D(d) q^2
    N=10**6; D=sum(1 for _ in range(N) if rng.random()<q)
    print("F4, J of %d lengths with y-d, y'-d<0: sum=%.0f, V about %.0f"%(N,D*q*q,math.sqrt(q**3*B*14)+14))

def pipeline(kind,n,h,kstar,m,K,g_mult,rng,theta=.1,rho=.3,Zfac=5):
    par=tree(kind,n,rng)
    S,H,top,depth,tailnode=split(par,h,kstar)
    Z_H=6*len(H); g=max(g_mult,4*Z_H) if H else 1
    Z=Z_H+int(Zfac*(len(S)+math.log(n))/rho)
    need=(1+theta)*n/(1-2*rho); B=g*math.ceil(need/(m*g)); M=m*B; top_=Z+M
    num=[None]*n; usedx=bytearray(top_); usedd=bytearray(top_)
    def put(v,x):
        assert not usedx[x]; usedx[x]=1; num[v]=x
    def edge(x,y):
        d=abs(x-y); assert d and not usedd[d],("length twice",d); usedd[d]=1
    # high hubs
    for v in sorted(H):
        nb=[num[par[v]]] if par[v] in H else []
        for x in range(Z_H):
            if not usedx[x] and all(not usedd[abs(x-y)] for y in nb): break
        else: raise Exception("zone H")
        put(v,x); [edge(x,y) for y in nb]
    high=[v for v in range(n) if v not in S and top[v]==v and par[v] in H]
    low=[v for v in range(n) if v not in S and top[v]==v and par[v] not in H]
    maxj=max((depth[v] for v in range(n) if v not in S),default=0)
    rounds=[('H',high),('0',low)]+[(j,[v for v in range(n) if v not in S and top[v]!=v and depth[v]==j]) for j in range(1,maxj+1)]
    thin={r for r,C in rounds if len(C)<n/200}
    q={r:(0 if r in thin else (1+theta)*len(C)/M) for r,C in rounds}
    assert sum(q.values())+2*rho<=1+1e-9
    ks=Counter(par[v] for v in high if v not in tailnode and 'H' not in thin); kap=sum(ks.values())
    strip={}
    if H:
        order=[]
        for s,k in ks.items(): order+=[s]*int((B//g)*k/kap)
        for a in range(m):
            row=order+[rng.choice(list(H)) for _ in range(B//g-len(order))]
            for i,s in enumerate(row): strip[a*(B//g)+i]=s
    def cls(u):
        for r,p in q.items():
            if u<p: return r
            u-=p
        if u<rho: return 'Res'
        if u<2*rho: return 'Hub'
        return None
    X=[cls(rng.random()) if x>=Z else None for x in range(top_)]
    D=[None]*top_
    qH=q['H']
    for d in range(max(1,Z_H),top_):
        p=None
        if H and d>=Z:
            t=(d-Z)//g; l=num[strip[t]]
            if (d-Z)%g+l<g: p=d+l
        if (p is not None and X[p]=='H') or (p is None and rng.random()<qH): D[d]='H'; continue
        u=rng.random()*(1-qH)
        for r,pp in q.items():
            if r=='H': continue
            if u<pp: D[d]=r; break
            u-=pp
        else:
            if u<rho: D[d]='Res'
            elif u<2*rho: D[d]='Hub'
    for v in sorted(S-H):
        nb=[num[u] for u in [par[v]] if u>=0 and u in S and num[u] is not None]+[num[c] for c in H if par[c]==v]
        assert len(nb)<=2
        for x in rng.sample(range(Z_H,Z),Z-Z_H):
            ds=[abs(x-y) for y in nb]
            if not usedx[x] and len(set(ds))==len(ds) and all(D[d]=='Hub' and not usedd[d] for d in ds): break
        else: raise Exception("low hubs")
        put(v,x); [edge(x,y) for y in nb]
    tailhub={par[s]:s for s in S if par[s]>=0 and par[s] not in S}
    Xr=[[x for x in range(Z+a*B,Z+(a+1)*B) if X[x]=='Res'] for a in range(m)]
    E={a for a in range(m) if a<K or a>m-1-K or abs(m-1-2*a)<=K}
    blk=lambda x:(x-Z)//B
    stats=Counter()
    for r,C in rounds:
        Xj=[[] for a in range(m)]
        if r not in thin:
            for x in range(Z,top_):
                if X[x]==r: Xj[blk(x)].append(x)
        reserve=[]; C=C[:]; rng.shuffle(C)
        for v in C:
            y=num[par[v]]
            if r in thin or v in tailnode or (par[v] not in S and blk(y) in E): reserve.append(v); stats['special']+=1; continue
            if par[v] in S: b=rng.randrange(m); eps=1
            else:
                a=blk(y); b=m-1-a+rng.randrange(-K,K+1); eps=1 if a<(m-1)/2 else -1
            L=Xj[b]; found=False
            for _ in range(60):
                if not L: break
                i=rng.randrange(len(L)); x=L[i]
                if r=='H':
                    t=(x-Z)//g
                    if strip[t]!=par[v] or (x-Z)%g<num[par[v]]: continue
                d=(x-y)*eps
                if d>0 and D[d]==r and not usedd[d] and d==abs(x-y):
                    L[i]=L[-1]; L.pop(); put(v,x); edge(x,y); found=True; break
            if found: stats['served']+=1
            else: reserve.append(v); stats['left']+=1
        for v in reserve:
            y=num[par[v]]; ys=[y]+([num[tailhub[v]]] if v in tailhub else [])
            b=rng.randrange(m)
            for x in rng.sample(Xr[b],len(Xr[b])):
                ds=[abs(x-z) for z in ys]
                if not usedx[x] and len(set(ds))==len(ds) and all(D[d]=='Res' and not usedd[d] for d in ds): break
            else: raise Exception("reserve ran out")
            put(v,x); [edge(x,z) for z in ys]
    # recount from the tree alone
    assert len(set(num))==n and None not in num
    lens={abs(num[v]-num[par[v]]) for v in range(1,n)}
    print(kind,n,"hubs",len(S),"high",len(H),"tails",len(tailnode),"numbers/n %.2f"%((max(num)+1)/n),"served %.1f%%"%(100*stats['served']/n),"all lengths different:",len(lens)==n-1)

rng=random.Random(1)
window_checks(); deal_checks(rng); bias(rng)
for kind in ['recursive','hubs','star','broom','path']:
    for n in (20000,100000):
        try: pipeline(kind,n,40,n//50,100,4,500,rng)
        except Exception as e: print(kind,n,"stopped:",str(e)[:60])
# structure only, many random trees
for t in range(600):
    k=rng.choice(['recursive','hubs','broom','path','star']); n=rng.randrange(6,400)
    split(tree(k,n,rng),rng.randrange(1,20),rng.randrange(1,20))
print("structure assertions passed on 600 trees")
# zone supply with |S| small: mean of good numbers when Z-Z_H = C|S|/rho^2 is C|S|, no ln n in it
for C in (8,100): print("|S|=1, C=%d: mean number of x with two HubD lengths = %d, needed for whp: >> ln n"%(C,C))
