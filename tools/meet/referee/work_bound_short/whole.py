"""Sections 5 and 6 of bound_B_30dec.md carried out on whole trees of the theorem's size (differences,
k-gracious), recounted from the definition. Written by referee from the text only.
usage: whole.py k [k ...]"""
import sys, random, math, time, collections, itertools
from functools import lru_cache

# ---------- trees (parent list, parent index < child) ----------
def path(n): return [-1]+list(range(n-1))
def legs(n,t):                      # spider with t long legs
    L=(n-1)//t; p=[-1]
    for i in range(1,n): p.append(0 if (i-1)%L==0 and (i-1)//L<t else i-1)
    return p
def comb(n,every,leaves):           # path with `leaves` leaves at every `every`-th spine node
    p=[-1]; last=0; s=0
    while len(p)<n:
        p.append(last); last=len(p)-1; s+=1
        if s%every==0:
            for _ in range(min(leaves,n-len(p))): p.append(last)
    return p
def subdivided(n,seg):              # random tree on few nodes with every edge made a long path
    p=[-1]; ends=[0]
    while len(p)<n:
        a=random.choice(ends)
        for _ in range(seg+random.randrange(3)):
            if len(p)>=n: break
            p.append(a); a=len(p)-1
        ends.append(a)
    return p
def rand(n): return [-1]+[random.randrange(i) for i in range(1,n)]

# ---------- blocks ----------
def zero_subset(pool,k):            # indices of k elements of pool with sum 0 mod k
    seen={(0,0):None}
    for i,z in enumerate(pool):
        for (c,s) in list(seen):
            if c<k:
                key=(c+1,(s+z)%k)
                if key not in seen: seen[key]=(i,(c,s))
        if (k,0) in seen: break
    key=(k,0); out=[]
    while key!=(0,0): i,key=seen[key]; out.append(i)
    return out
def egz_cut(nodes,z,k):             # cut nodes into blocks of k with z-sum 0
    by=collections.defaultdict(list)
    for u in nodes: by[z[u]].append(u)
    blocks=[]; pool=[]
    for v,lst in by.items():
        while len(lst)>=k: blocks.append(lst[-k:]); del lst[-k:]
        pool+=lst
    while len(pool)>=2*k:
        idx=set(zero_subset([z[u] for u in pool[:2*k-1]],k))
        blocks.append([pool[i] for i in idx]); pool=[u for i,u in enumerate(pool) if i not in idx]
    if pool:
        assert len(pool)==k and sum(z[u] for u in pool)%k==0, "rest not a block"
        blocks.append(pool)
    return blocks
@lru_cache(maxsize=None)
def hall(zs,k):                     # y permutation of Z_k with y - zs distinct
    assert sum(zs)%k==0
    y=[None]*k
    def go(i,uy,ud):
        if i==k: return True
        for a in range(k):
            d=(a-zs[i])%k
            if not(uy>>a&1) and not(ud>>d&1):
                y[i]=a
                if go(i+1,uy|1<<a,ud|1<<d): return True
        return False
    assert go(0,0,0)
    return tuple(y)
def swap_repair(y,l,k,K):
    D=len(y); c=[0]*k; where=[set() for _ in range(k)]
    for i in range(D): d=(y[i]-l[i])%k; c[d]+=1; where[d].add(i)
    for z0 in range(k):
        while c[z0]>K:
            i=next(iter(where[z0]))
            while True:
                j=random.randrange(D); d1=(y[j]-l[i])%k; d2=(y[i]-l[j])%k
                if c[d1]<K-1 and c[d2]<K-1: break
            w=(y[j]-l[j])%k
            c[z0]-=1; c[w]-=1; where[z0].discard(i); where[w].discard(j)
            y[i],y[j]=y[j],y[i]; c[d1]+=1; c[d2]+=1; where[d1].add(i); where[d2].add(j)
    assert max(c)<=K

class Fail(Exception): pass

def build(par,k,mode=""):
    """mode: '' or a control: 'noC' (violate C), 'wrongr', 'oneclass' (all h=0)."""
    n=len(par); m=n-1
    adj=[[] for _ in range(n)]; col=[0]*n
    for i in range(1,n): adj[i].append(par[i]); adj[par[i]].append(i); col[i]=1-col[par[i]]
    deg=[len(a) for a in adj]; leaves=[u for u in range(n) if deg[u]==1]
    c=max(collections.Counter(adj[u][0] for u in leaves).values())
    L=math.log(32*k*k); W=n/k
    assert m>=5e4*k*L
    Nw=[n//k+(y<n%k) for y in range(k)]           # counts among 0..m
    Mw=[0]*k
    for y in range(k): Mw[y]=m//k+(1<=y<=m%k)
    case=5 if len(leaves)>=n/9 else 6
    if case==5:
        assert m>=144*c*k*math.log(8*k*k), "outside theorem"
        top=max((0,1),key=lambda t:sum(col[u]==t for u in leaves))
        I=[u for u in leaves if col[u]==top]
    else:
        good=[u for u in range(n) if deg[u]==2 and all(deg[v]==2 for v in adj[u])]
        best=[]
        for t in (0,1):
            used=bytearray(n); S=[]
            for u in good:
                if col[u]==t and not used[u] and not any(used[v] for v in adj[u]):
                    S.append(u); used[u]=1
                    for v in adj[u]: used[v]=1
            if len(S)>len(best): best,top=S,t
        I=best
    q=len(I); assert q>=n/18
    sg=[1 if col[u]==top else -1 for u in range(n)]   # length = x(top)-x(bottom)
    inI=bytearray(n)
    for u in I: inI[u]=1
    n1=-(-q//4); h={}
    if case==6:
        for i,u in enumerate(I): h[u]=0 if mode=="oneclass" else int(i<n1)
        mate={}
        for u in I:
            v,w=adj[u]; mate[v]=(u,0); mate[w]=(u,1)
    outE=[(i,par[i]) if sg[i]==1 else (par[i],i) for i in range(1,n) if not inI[i] and not inI[par[i]]]
    x=[0]*n; z={}; tries=0; stat=collections.Counter()
    while True:
        tries+=1
        if tries>50*k: raise Fail("no numbering with all three properties")
        if case==5:
            for r in range(n):
                if not inI[r]: x[r]=random.randrange(k)
            for u in I: z[u]=x[adj[u][0]]
        else:
            for u in I: z[u]=random.randrange(k)
            for r in range(n):
                if inI[r]: continue
                if r in mate:
                    u,s=mate[r]; x[r]=(z[u]+s*h[u])%k
                else: x[r]=random.randrange(k)
        N=Nw[:]; M=Mw[:]
        for r in range(n):
            if not inI[r]: N[x[r]]-=1
        for a,b in outE: M[(x[a]-x[b])%k]-=1
        assert sum(N)==q and sum(M)==(q if case==5 else 2*q)
        D=math.sqrt((2.2 if case==5 else 3)*W*L); f=1 if case==5 else 2
        flat=all(abs(v-q/k)<=D+1 for v in N) and all(abs(v-f*q/k)<=D+1 for v in M)
        if case==5:
            nz=collections.Counter(z.values()); pat=all(nz[a]>=q/(2*k) for a in range(k))
            lhs=sum(z.values()); rhs=sum(y*N[y] for y in range(k))-sum(l*M[l] for l in range(k))
        else:
            nz=collections.Counter((z[u],h[u]) for u in I)
            pat=mode=="oneclass" or all(nz[a,1]>=W/144 and nz[a,0]>=.0374*W for a in range(k))
            lhs=sum(2*z[u]+h[u] for u in I); rhs=2*sum(y*N[y] for y in range(k))-sum(l*M[l] for l in range(k))
        C=(lhs-rhs)%k==0
        stat['flatfail']+=not flat; stat['patfail']+=not pat; stat['C']+=C
        stat['dev']=max(stat['dev'],max(max(abs(v-q/k) for v in N),max(abs(v-f*q/k) for v in M))/D)
        if flat and pat and (C != (mode=="noC")): break
    free=collections.defaultdict(list)
    for u in I: free[(z[u],h.get(u,0))].append(u)
    Y=list(range(k))
    if case==5:
        s=min(N+M); assert s>0
        a=[v-s for v in N]; b=[v-s for v in M]
        ys=[y for y in Y for _ in range(a[y])]; ls=[l for l in Y for _ in range(b[l])]
        random.shuffle(ys)
        assert max(a+b)<=2*D0(W,L,2.2)+2
        swap_repair(ys,ls,k,max(a)+max(b)+2)
        for y,l in zip(ys,ls):
            u=free[((y-l)%k,0)].pop(); x[u]=y
        rest=[u for v in free.values() for u in v]
        classes=[rest]
    else:
        s=min(min(N),min(v//2 for v in M))-6; assert s>0
        a=[v-s for v in N]; b=[v-2*s for v in M]; Dn=q-k*s
        D6=math.sqrt(3*W*L)
        assert min(a)>=6 and max(a)<=2*D6+8 and min(b)>=12 and max(b)<=3*D6+15 and sum(a)==Dn>=6*k and sum(b)==2*Dn
        J=[]; acc=0
        for j in range(k-1):
            acc+=b[j]
            if acc%2: J.append(j)
        left=b[:]
        for j in J: left[j]-=1; left[j+1]-=1
        assert all(v%2==0 and v>=10 for v in left)
        def pairs(r):
            lf=left[:]; T1=[(j+1)%k for j in J]
            for i in range(r):
                j=i%k; lf[j]-=2; lf[(j+1)%k]-=2; T1+=[(j+1)%k]*2
            assert all(v>=0 and v%2==0 for v in lf)
            T0=[t for t in range(k) for _ in range(lf[t]//2)]
            return T1,T0
        sz=sum(z.values()); good_r=[]; t1ok=[]
        for r in range(k,2*k):
            if (len(J)+2*r-n1)%k: continue
            T1,T0=pairs(r); Z=sum(y*a[y] for y in Y)-sum(T1)-sum(T0)
            t1ok.append(r)
            if (Z-sz)%k==0: good_r.append(r)
        if mode=="oneclass" or mode=="noC":
            if not good_r: raise Fail("no r (t1 candidates %d)"%len(t1ok))
        else:
            assert len(t1ok)==(1 if k%2 else 2) and len(good_r)==1, (t1ok,good_r)
        r=good_r[0]
        if mode=="wrongr":
            r=next(v for v in range(k,2*k) if v!=r and (v in t1ok or k%2))
        T1,T0=pairs(r)
        t1=len(T1); assert 2*k<=t1<5*k<=Dn and len(T1)+len(T0)==Dn
        assert max(collections.Counter(T1).values())<=5 and max(collections.Counter(T0).values())<=1.5*D6+7.5
        # type 1: all numbers but the last, each at most 5 times
        av=a[:]; ys=[]; used=[0]*k
        for i in range(t1-1):
            y=random.choice([v for v in Y if used[v]<5 and av[v]>0]); used[y]+=1; av[y]-=1; ys.append(y)
        want=(sum(z[u] for u in I if h[u]==1)+sum(T1)-sum(ys))%k
        ys.append(want); av[want]-=1; assert av[want]>=0
        swap_repair(ys,T1,k,13)
        for y,t in zip(ys,T1): u=free[((y-t)%k,1)].pop(); x[u]=y
        ys0=[y for y in Y for _ in range(av[y])]; random.shuffle(ys0)
        swap_repair(ys0,T0,k,max(av)+max(collections.Counter(T0).values())+2)
        assert max(av)+max(collections.Counter(T0).values())+2<=3.5*D6+17.5
        for y,t in zip(ys0,T0): u=free[((y-t)%k,0)].pop(); x[u]=y
        classes=[[u for key,v in free.items() if key[1]==cl for u in v] for cl in (0,1)]
    nb=0
    for rest in classes:
        if mode in ("noC","wrongr","oneclass"):
            if len(rest)%k or sum(z[u] for u in rest)%k: raise Fail("leftover class: size mod k %d, sum %d"%(len(rest)%k,sum(z[u] for u in rest)%k))
        for B in egz_cut(rest,z,k):
            B.sort(key=lambda u:z[u])
            for u,y in zip(B,hall(tuple(z[u] for u in B),k)): x[u]=y
            nb+=1
    assert nb==s
    recount(par,x,col,top,k)
    return dict(n=n,c=c,case=case,q=q,tries=tries,**stat)

def D0(W,L,a): return math.sqrt(a*W*L)

def recount(par,x,col,top,k):
    """from the definition: nodes as often as 0..m, lengths as often as 1..m (mod k)"""
    n=len(par); m=n-1
    nodes=collections.Counter(v%k for v in x)
    assert all(0<=v<k for v in x)
    lens=collections.Counter((x[i]-x[par[i]] if col[i]==top else x[par[i]]-x[i])%k for i in range(1,n))
    want_n=collections.Counter(i%k for i in range(m+1)) if n<10**5 else {r:len(range(r,m+1,k)) for r in range(k)}
    want_l={r:len(range(r if r else k,m+1,k)) for r in range(k)}
    for r in range(k):
        assert nodes[r]==want_n[r], ("node count",r,nodes[r],want_n[r])
        assert lens[r]==want_l[r], ("length count",r,lens[r],want_l[r])

if __name__=="__main__":
    for k in map(int,sys.argv[1:]):
        random.seed(1000+k)
        n=int(5e4*k*math.log(32*k*k))+2+random.randrange(k)
        trees=[("path",lambda:path(n)),("legs7",lambda:legs(n,7)),("subdiv",lambda:subdivided(n,200)),
               ("comb_few",lambda:comb(n,9,1)),("comb_9th",lambda:comb(n,max(1,8),1)),
               ("comb_leaves",lambda:comb(n,1,max(1,k-1))),("random",lambda:rand(n))]
        for name,f in trees:
            t=time.time(); r=build(f(),k)
            print(k,name,"GRACIOUS",{a:(round(v,2) if a=='dev' else v) for a,v in r.items()},"%.0fs"%(time.time()-t),flush=True)
        ctr=path(n)
        for mode in (["noC","wrongr"]+(["oneclass"] if k>1 else [])):
            out=[]
            for trial in range(4):
                try: build(ctr,k,mode); out.append("built")
                except (Fail,AssertionError,IndexError) as e: out.append("FAIL: "+str(e)[:60])
            print(k,"control",mode,collections.Counter(out).most_common(3),flush=True)
