# Referee A's own program for Theorem 4 of src/alltrees/LINEAR.md, with SMALL constants.
# Tests the steps, not the statement. Every labelling is recounted from the definition.
import random, itertools, math, sys
from collections import Counter, deque

class G:
    def __init__(s, ds):
        s.els = list(itertools.product(*[range(d) for d in ds])); ix={e:i for i,e in enumerate(s.els)}
        s.k=len(s.els)
        s.A=[[ix[tuple((a+b)%d for a,b,d in zip(x,y,ds))] for y in s.els] for x in s.els]
        s.neg=[ix[tuple((-a)%d for a,d in zip(x,ds))] for x in s.els]
    def add(s,a,b): return s.A[a][b]
    def sub(s,a,b): return s.A[a][s.neg[b]]
    def sm(s,it):
        r=0
        for a in it: r=s.A[r][a]
        return r

def number_inner(g, par, fac, rng, cap=True):
    i=len(par); k=g.k; kap=math.ceil(fac*i/k)+1
    x=[0]*i; nc=[0]*k; ec=[0]*k; worst=0
    for r in range(i):
        p=par[r]
        ok=[a for a in range(k) if (not cap) or (nc[a]<kap and (p<0 or ec[g.add(a,x[p])]<kap))]
        worst=max(worst,k-len(ok))
        a=rng.choice(ok); x[r]=a; nc[a]+=1
        if p>=0: ec[g.add(a,x[p])]+=1
    if cap: assert worst<=2*i//kap and max(nc)<=kap and max(ec)<=kap
    return x,nc,ec,kap

def targets(g,n,need,rng,adjust=True):
    k=g.k; j=n%k; jj=(n-1)%k
    def mk(tot,S): return [tot//k+(1 if a in S else 0) for a in range(k)]
    def sig(N): return g.sm(a for a in range(k) for _ in range(N[a]%(k*1)) ) 
    for trial in range(20000):
        S=set(rng.sample(range(k),j)); T=set(rng.sample(range(k),jj))
        N=mk(n,S); M=mk(n-1,T)
        def s(C): 
            r=0
            for a in range(k):
                for _ in range(C[a]%k): r=g.add(r,a)   # k*a = 0
            return r
        if not adjust or g.sub(s(M),s(N))==need: return N,M
    raise RuntimeError("no targets")

def match(g,a,b,w,c,lam):
    "augmenting paths; returns (list of pairs, longest path) or None"
    k=g.k; fa=a[:]; fb=b[:]; P=Counter(); use=[0]*k; longest=0
    d=sum(a)
    for step in range(d):
        openz=[z for z in range(k) if w[z]>0 and use[z]<=c[z]-lam]
        prev_y={}; prev_l={}
        Q=deque(y for y in range(k) if fa[y]>0)
        for y in Q: prev_y[y]=None
        partners={}
        for (y,l),m in P.items():
            if m>0: partners.setdefault(l,[]).append(y)
        end=None
        while Q and end is None:
            y=Q.popleft()
            for z in openz:
                l=g.sub(y,z)
                if l in prev_l: continue
                prev_l[l]=y
                if fb[l]>0: end=l; break
                for y2 in partners.get(l,[]):
                    if y2 not in prev_y: prev_y[y2]=l; Q.append(y2)
        if end is None: return None
        l=end; joins=0; fb[end]-=1
        while True:
            y=prev_l[l]; P[(y,l)]+=1; use[g.sub(y,l)]+=1; joins+=1
            l0=prev_y[y]
            if l0 is None: fa[y]-=1; break
            P[(y,l0)]-=1; use[g.sub(y,l0)]-=1; l=l0
        longest=max(longest,joins)
        assert all(use[z]<=c[z] for z in range(k)), "capacity"
    pairs=[p for p,m in P.items() for _ in range(m)]
    return pairs,longest

def hall(g,c,rng):
    "M. Hall: permutation al of G with al[i]-c[i] also a permutation; needs sum c = 0"
    k=g.k; assert g.sm(c)==0
    cur=[0]*k; al=list(range(k))
    for t in range(k-1):
        if cur[t]==c[t]: continue
        p,q=t,k-1
        ncp=c[t]; ncq=g.sub(g.add(cur[p],cur[q]),ncp)
        U=[al[p],al[q]]; V=[g.sub(al[p],cur[p]),g.sub(al[q],cur[q])]
        beta={g.sub(al[i],cur[i]):i for i in range(k) if i not in(p,q)}
        cur[p],cur[q]=ncp,ncq
        idx=p; u1,u2=U; v1,v2=V
        for it in range(20*k*k):
            hit=None
            for u,o in ((u1,u2),(u2,u1)):
                for v,ov in ((v1,v2),(v2,v1)):
                    if g.sub(u,v)==cur[idx]: hit=(u,v,o,ov)
            if hit:
                u,v,o,ov=hit; al[idx]=u; al[q]=o
                assert g.sub(o,ov)==cur[q]; break
            b=g.sub(u1,cur[idx]); j=beta.pop(b); al[idx]=u1; beta[b]=idx
            aj=al[j]; idx=j; u1,u2=u2,aj
        else: raise RuntimeError("hall loop")
    assert len(set(al))==k and len({g.sub(al[i],c[i]) for i in range(k)})==k
    return al

def zerosum_block(g,pool,rng):
    "k of the first 2k-1 patterns with sum 0 (EGZ), by DP"
    k=g.k; items=pool[:2*k-1]
    layers=[{0:()}]+[dict() for _ in range(k)]
    for i,(z,_) in enumerate(items):
        for n in range(min(i+1,k),0,-1):
            for s,t in layers[n-1].items():
                s2=g.add(s,z)
                if s2 not in layers[n]: layers[n][s2]=t+(i,)
    return layers[k][0]

def run(ds,par,t,seed,heavy,capw,fac=4,lam=3,cap=True,adjust=True,full=True,subgroup=None):
    g=G(ds); k=g.k; rng=random.Random(seed); i=len(par)
    deg=[t[r]+(par[r]>=0) for r in range(i)]
    for r in range(i):
        if par[r]>=0: deg[par[r]]+=1
    assert min(deg)>=2
    x,nc,ec,kap=number_inner(g,par,fac,rng,cap)
    if subgroup is not None:   # control: all inner numbers forced into a subgroup
        x=[rng.choice(subgroup) for _ in range(i)]
        nc=[x.count(a) for a in range(k)]; es=[g.add(x[r],x[par[r]]) for r in range(i) if par[r]>=0]; ec=[es.count(a) for a in range(k)]
    n=i+sum(t)
    need=0
    for r in range(i):
        for _ in range((deg[r]-1)%k): need=g.add(need,x[r])
    Ns,Ms=targets(g,n,need,rng,adjust)
    N=[Ns[a]-nc[a] for a in range(k)]; M=[Ms[a]-ec[a] for a in range(k)]
    q=sum(t); assert sum(N)==q==sum(M)
    M0=2*kap+4; s=min(N+M)-M0
    if s<0: return "s<0"
    a=[v-s for v in N]; b=[v-s for v in M]
    if max(a+b)>2*M0: return "window"
    w=[0]*k; c=[0]*k; byz={}
    for r in range(i):
        z=g.neg[x[r]]; c[z]+=t[r]
        if t[r]>=heavy: w[z]+=min(t[r],capw)
        byz.setdefault(z,[]).extend([r]*t[r])
    res=match(g,a,b,w,c,lam)
    if res is None: return "match fails"
    pairs,longest=res
    if not full: return "matched, path %d"%longest
    y={}
    for z in byz: rng.shuffle(byz[z])
    for (yy,l) in pairs:
        r=byz[g.sub(yy,l)].pop(); y.setdefault(r,[]).append(yy)
    pool=[(z,r) for z,rs in byz.items() for r in rs]; rng.shuffle(pool)
    assert len(pool)==k*s
    if g.sm(z for z,_ in pool)!=0: return "leftover pattern sum != 0"
    while pool:
        if len(pool)>k: ids=set(zerosum_block(g,pool,rng))
        else: ids=set(range(k))
        block=[pool[j] for j in ids]; pool=[p for j,p in enumerate(pool) if j not in ids]
        al=hall(g,[z for z,_ in block],rng)
        for (z,r),num in zip(block,al): y.setdefault(r,[]).append(num)
    V=Counter(x); E=Counter(g.add(x[r],x[par[r]]) for r in range(i) if par[r]>=0)
    for r in range(i):
        assert len(y.get(r,[]))==t[r]
        for v in y[r]: V[v]+=1; E[g.add(v,x[r])]+=1
    for C,tot in ((V,n),(E,n-1)):
        vals=[C[a] for a in range(k)]; assert sum(vals)==tot
        if max(vals)-min(vals)>1: return "NOT cordial"
    return "cordial (n=%d, path %d, kappa %d)"%(n,longest,kap)

def shape(kind,i,rng):
    if kind=="path": return [r-1 for r in range(i)]
    if kind=="star": return [-1]+[0]*(i-1)
    return [-1]+[rng.randrange(r) for r in range(1,i)]

if __name__=="__main__":
    rng=random.Random(1)
    print("== positive runs: whole trees recounted")
    tally=Counter()
    for ds in ([16],[2,2,2,2],[3,3,3],[31],[2,2,8],[5,5]):
        k=math.prod(ds)
        for kind in ("path","star","random"):
            for i in (3,k//2,2*k):
                t=[rng.randint(12,40) for _ in range(i)]
                tot=60*k+20*i
                while sum(t)<tot: t[rng.randrange(i)]+=rng.randint(5,30)
                out=run(ds,shape(kind,i,rng),t,rng.randrange(10**6),heavy=12,capw=max(12,k//2))
                tally[out.split(" (")[0]]+=1
                if not out.startswith("cordial"): print(ds,kind,i,out)
    print(dict(tally))
    print("== controls (should fail)")
    par=shape("random",40,random.Random(2)); t=[60]*40
    print("no target adjustment:",[run([31],par,t,s,12,20,adjust=False)[:28] for s in range(5)])
    print("patterns in index-2 subgroup:",[run([16],par,t,s,12,20,subgroup=list(range(0,16,2)))[:28] for s in range(5)])
    print("lambda above every capacity:",[run([31],par,t,s,12,20,lam=10**6)[:28] for s in range(3)])
    print("too few leaves:",run([31],par,[3]*40,0,1,20))
    g=G([101]); r=random.Random(3); x,nc,ec,kap=number_inner(g,shape("star",500,r),4,r,cap=False)
    print("no cap, star: max number use",max(nc),"max sum use",max(ec),"cap would be",kap)
