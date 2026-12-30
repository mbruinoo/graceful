# Referee A: section 3 of ALLTREES.md run as an algorithm, C and K made small by hand,
# then section 2's numbering built and recounted from the definitions. Standard library only.
import math, random, itertools
from collections import Counter

def elements(mods): return list(itertools.product(*[range(d) for d in mods]))
def add(a,b,mods): return tuple((x+y)%d for x,y,d in zip(a,b,mods))
def neg(a,mods): return tuple((-x)%d for x,d in zip(a,mods))

class Tree:
    def __init__(s): s.adj=[set()]
    def new(s,p):
        v=len(s.adj); s.adj.append({p}); s.adj[p].add(v); return v

def build(k,C,K,t,mode,rng):
    """grow in reverse: a small core, then bunches hung in many rounds"""
    T=Tree()
    core=int(K) if mode!="star" else 1
    for i in range(core):
        p=i if mode=="pathcore" else (0 if mode=="star" else rng.randrange(i+1))
        T.new(p)
    m=core
    while m < t*K:
        # smallest bunch with more than (new size)/C leaves, a multiple of k
        s=k*(int(m/(C-1))//k+1)
        if mode=="big": s*=rng.randrange(1,6)
        leaves=[v for v in range(len(T.adj)) if len(T.adj[v])==1]
        if mode in("minimal","pathcore","random_extra","big"): v=rng.choice(leaves)      # a new inner node every round
        elif mode=="chain": v=len(T.adj)-1                                             # hang at the last leaf
        elif mode=="star": v=0
        else: v=rng.randrange(len(T.adj))                                              # "anywhere"
        if mode=="random_extra": s+=rng.randrange(k)
        for _ in range(s): T.new(v)
        m+=s
    return T

def reduce(T,k,C,K,rng,pick):
    """section 3. returns (status, chosen nodes, alive set, rounds)"""
    adj=[set(a) for a in T.adj]; alive=set(range(len(adj))); chosen=[]
    m=len(alive)-1; m0=m; r=0
    lv={}
    for v in alive: lv[v]=sum(1 for w in adj[v] if len(adj[w])==1)
    while m>K:
        cand=[v for v in alive if lv[v]>m/C]
        if not cand: return ("S",chosen,alive,r)
        v = max(cand,key=lambda u:lv[u]) if pick=="max" else (min(cand,key=lambda u:(lv[u],u)) if pick=="min" else rng.choice(cand))
        leaves=[w for w in adj[v] if len(adj[w])==1]
        rm=len(leaves)//k*k
        assert rm >= m/(2*C), ("share",rm,m,C,k)
        for w in rng.sample(leaves,rm):
            adj[v].discard(w); adj[w].clear(); alive.discard(w); del lv[w]
        lv[v]=sum(1 for w in adj[v] if len(adj[w])==1)
        if len(adj[v])==1:
            (p,)=adj[v]; lv[p]+=1
        m-=rm; r+=1; chosen.append(v)
        assert len(alive)==m+1
    assert r <= 1+2*C*math.log(m0/K)+1e-9
    return ("done",chosen,alive,r)

def wanted(n,mods):
    E=elements(mods); zero=E[0]; k=len(E)
    N={a:n//k for a in E}
    for a in E[:n%k]: N[a]+=1          # zero is first
    M=dict(N); M[zero]-=1
    return E,N,M

def label_sums(T,mods,inner_value=None):
    n=len(T.adj); E,N,M=wanted(n,mods); zero=E[0]
    iv=zero if inner_value is None else inner_value
    inner=[v for v in range(n) if len(T.adj[v])>1]
    pool=dict(N); pool[iv]-=len(inner)
    if pool[iv]<0: return False
    x=[None]*n
    for v in inner: x[v]=iv
    it=(a for a in E for _ in range(pool[a]))
    for v in range(n):
        if x[v] is None: x[v]=next(it)
    nodes=Counter(x); edges=Counter(add(x[u],x[v],mods) for u in range(n) for v in T.adj[u] if u<v)
    return all(max(c[a] for a in E)-min(c[a] for a in E)<=1 for c in (nodes,edges))

def label_diff(T,k,breakpair=False,inner_value=0):
    n=len(T.adj); E,N,M=wanted(n,(k,)); N=[N[(a,)] for a in range(k)]
    col=[None]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in T.adj[u]:
            if col[v] is None: col[v]=1-col[u]; st.append(v)
    inner=[v for v in range(n) if len(T.adj[v])>1]; leaves=[v for v in range(n) if len(T.adj[v])==1]
    top=0 if sum(col[v]==0 for v in leaves)*2>=len(leaves) else 1
    bot=[v for v in leaves if col[v]!=top]; tops=[v for v in leaves if col[v]==top]
    pool=list(N); pool[inner_value]-=len(inner)
    if pool[inner_value]<0: return False
    x=[None]*n
    for v in inner: x[v]=inner_value
    s=n//k; need=len(bot); vals=[]
    if need%2: vals.append(0); pool[0]-=1; need-=1
    used=Counter()
    for y in range(1,k):
        z=(-y)%k
        if y<z:
            while need and used[y]<s and used[y]<pool[y] and used[z]<pool[z]:
                vals+= [y,z]; used[y]+=1; used[z]+=1; need-=2
    if k%2==0:
        h=k//2
        while need and used[h]+2<=min(s,pool[h]): vals+=[h,h]; used[h]+=2; need-=2
    if need: return False
    for a,c in used.items(): pool[a]-=c
    if breakpair and not vals: return None
    if breakpair:
        for j,y in enumerate(vals):
            if y and 2*y%k:
                z=(-y)%k
                # replace one -y partner by y: symmetry broken
                i=vals.index(z); vals[i]=y; pool[y]-=1; pool[z]+=1; break
        else: return None
    if min(pool)<0: return False
    for v,y in zip(bot,vals): x[v]=y
    it=(a for a in range(k) for _ in range(pool[a]))
    for v in tops: x[v]=next(it)
    nodes=Counter(x)
    edges=Counter()
    for u in range(n):
        if col[u]==top:
            for v in T.adj[u]: edges[(x[u]-x[v])%k]+=1
    W=Counter(i%k for i in range(n)); W2=Counter(i%k for i in range(1,n))
    return all(nodes[a]==W[a] and edges[a]==W2[a] for a in range(k))

GROUPS=[(2,),(3,),(4,),(2,2),(5,),(6,),(7,),(8,),(2,4),(2,2,2),(3,3),(12,),(2,2,3),(16,),(4,4),(2,2,2,2),(9,3)]

def run(C,Kf,tf,label,groups,modes,seeds=1,assert_=True):
    stats=Counter(); worst=-1e9
    for mods in groups:
        k=1
        for d in mods: k*=d
        K=Kf(k,C); t=tf(k)
        if t*K>60000: continue
        for mode in modes:
            for seed in range(seeds):
                rng=random.Random(f"{mods} {mode} {seed} {C} {K}")
                T=build(k,C,K,t,mode,rng)
                st,chosen,alive,r=reduce(T,k,C,K,rng,("max","min","rnd")[seed%3])
                if st=="S": stats["left to (S)"]+=1; continue
                n=len(T.adj); m=n-1
                inner={v for v in range(n) if len(T.adj[v])>1}
                assert inner <= alive|set(chosen), "inner-node containment"
                J=1+2*C*math.log(m/K)
                assert len(inner)<=K+1+J
                stats["trees"]+=1; stats["rounds"]+=r
                stats["twice"]+= len(chosen)-len(set(chosen))
                ok=len(inner)<=n/k-3 and n>=6*k
                worst=max(worst,len(inner)/(n/k-3))
                if not ok:
                    stats["bound i<=n/k-3 broken"]+=1
                    if assert_: raise AssertionError((mods,mode,len(inner),n))
                    continue
                assert label_sums(T,mods), ("sums",mods,mode)
                stats["sums ok"]+=1
                if len(mods)==1 and k>=3:
                    assert label_diff(T,k), ("diff",k,mode); stats["diff ok"]+=1
                    if label_sums(T,mods,inner_value=(1,)): stats["control inner=1 passed (sums)"]+=1
                    else: stats["control inner=1 failed (sums)"]+=1
                    b=label_diff(T,k,breakpair=True)
                    if b is not None: stats["control pair broken: fail" if not b else "control pair broken: PASSED"]+=1
    print(label,dict(stats),"worst i/(n/k-3)=%.3f"%worst)

modes=["minimal","pathcore","chain","random_extra","big","anywhere","star"]
for C in (3,5,10,25):
    run(C,lambda k,C:2*k*C,lambda k:2*k+2,f"C={C} K=2kC, t=2k+2:",GROUPS,modes,seeds=3)
run(8,lambda k,C:max(2*k*C,6*k)*3,lambda k:2*k+2,"C=8 K=6kC:",GROUPS,modes)
# controls on the constants: these are allowed to break the inner-node bound
run(60,lambda k,C:2*k,lambda k:2*k+2,"CONTROL K=2k << 2kC:",GROUPS,["minimal","chain"],assert_=False)
run(10,lambda k,C:2*k*C,lambda k:max(2,k//3),"CONTROL t=k/3 (too small):",GROUPS,["minimal","chain"],assert_=False)

# the c-large end of (S), step 5.1: every hub carries exactly c leaves, hubs = q/c
def tail(h,p,cut):
    return sum(math.exp(math.lgamma(h+1)-math.lgamma(j+1)-math.lgamma(h-j+1)+j*math.log(p)+(h-j)*math.log1p(-p)) for j in range(int(cut)+1))
for k in (2,3,8,64,512):
    h=math.ceil(8*k*math.log(8*k*k))     # q/c at n=144 c k ln(8k^2), q=n/18
    P=tail(h,1/k,h/(2*k))
    print(f"(S) pattern tail k={k}: hubs {h}, exact {P:.2e} <= 1/(8k^2)={1/(8*k*k):.2e}: {P<=1/(8*k*k)}")

# inequality of section 3 and the two sizes quoted
for k,g,q in ((4,2,1.2e7),(8,3,5.5e7)):
    C=144*k*math.log(8*k*k); K=max(5e4*k*math.log(32*k*k),576*g*k*math.log(16*g*k*k),2*k*C); print("size",k,(2*k+2)*K,q)
bad=0
for k in range(2,3000):
    g=int(math.log2(k)); C=144*k*math.log(8*k*k); K=max(5e4*k*math.log(32*k*k),576*g*k*math.log(16*g*k*k),2*k*C)
    for t in (2*k+2,4*k,10*k,100*k,1e6*k):
        m=math.ceil(t*K); J=1+2*C*math.log(m/K)
        bad+= not (K+1+J <= (m+1)/k-3 and K>=2*k*C and m/C>2*k)
print("inequality failures k<3000:",bad)

# Cichacz et al. 2025: C(a,b), a = -1 mod m^2, A = Z9 x Z3, at a size beyond |A|
def double_star(a,b):
    T=Tree(); T.new(0)
    for _ in range(a): T.new(0)
    for _ in range(b): T.new(1)
    return T
for a,b in ((80,80),(8+9*100,17),(8,8+27*20)):
    print("C(%d,%d) Z9xZ3-cordial numbering found:"%(a,b),label_sums(double_star(a,b),(9,3)))
