"""Section 5 and 6 of short_B_30dec.md for sums in A = product of cyclic groups: whole trees of the theorem's
size, labelled and recounted from the definition, with controls. Referee's own, from the text only.
  python3 groups.py whole 2,2 3,3     whole trees
  python3 groups.py pairs             steps 3-4 alone, many groups, random excess
  python3 groups.py small             paths of 4,5 nodes in Z2xZ2 (brute force)"""
import sys, random, math, collections, itertools, time
from functools import lru_cache
import numpy as np
from whole import path, legs, comb, subdivided, rand

class Fail(Exception): pass

class G:
    def __init__(s,ds):
        s.ds=ds; s.g=len(ds); s.els=list(itertools.product(*[range(d) for d in ds])); s.k=len(s.els)
        ix={e:i for i,e in enumerate(s.els)}; s.ix=ix
        s.add=[[ix[tuple((a+b)%d for a,b,d in zip(x,y,ds))] for y in s.els] for x in s.els]
        s.neg=[ix[tuple((-a)%d for a,d in zip(x,ds))] for x in s.els]
        s.sub=[[s.add[a][s.neg[b]] for b in range(s.k)] for a in range(s.k)]
        s.e=[0]+[ix[tuple(int(i==j) for j in range(s.g))] for i in range(s.g)]
        s.A=np.array(s.add); s.N=np.array(s.neg)
    def mul(s,n,a): return s.ix[tuple((n*c)%d for c,d in zip(s.els[a],s.ds))]
    def sum(s,it):
        r=0
        for a in it: r=s.add[r][a]
        return r
    def sig(s,cnt): return s.sum(s.mul(c,a) for a,c in enumerate(cnt))

def pairs(A,a,b,n,sz,mode=""):
    """steps 3 and 4. a,b excess; n[i] class sizes (i=1..g); sz = sum of z. returns list of (type,top)"""
    k,g,ds=A.k,A.g,A.ds; left=list(b); P=[]
    def use(i,t,lf=left):
        lf[t]-=1; lf[A.sub[t][A.e[i]]]-=1; P.append((i,t))
    par=[v%2 for v in b]
    for c in sorted(range(1,k),key=lambda c:-sum(A.els[c])):
        if par[c]:
            i=next(j for j,v in enumerate(A.els[c]) if v)+1
            use(i,c); par[c]=0; par[A.sub[c][A.e[i]]]^=1
    assert par[0]==0 and all(v%2==0 for v in left)
    def mult(i,j): return A.mul(j,A.e[i])
    if k%2==0 and mode!="noparity":
        for i in range(1,g+1):
            d=ds[i-1]
            if d%2 and (sum(p[0]==i for p in P)-n[i])%2:
                for j in range(d): use(i,mult(i,j))
    full={i:[mult(i,j) for j in range(ds[i-1])] for i in range(1,g+1) if ds[i-1]%2==0}
    half={i:[mult(i,j) for j in range(1,ds[i-1],2)]*2 for i in full}
    for i in full:
        for t in full[i]: use(i,t)
    cnt={i:sum(p[0]==i for p in P) for i in range(1,g+1)}
    r={}
    for i in range(1,g+1):
        ok=[v for v in range(1,k+1) if (cnt[i]+2*v-n[i])%k==0]
        if not ok: raise Fail("no r_i")
        r[i]=ok[0] if mode!="randr" else random.randint(1,k)
        for c in random.sample(range(k),r[i]):
            t=A.add[c][A.e[i]]; use(i,t); use(i,t)
    assert min(left)>=0 and all(v%2==0 for v in left), "not enough values"
    for l in range(k): P+=[(0,l)]*(left[l]//2)
    Z=A.sub[A.sig(a)][A.sum(t for _,t in P)]
    diff=A.sub[Z][sz]
    if mode!="noC": assert A.mul(2,diff)==0, "2(Z - sum z) != 0"
    flip=[i for i in full if A.els[diff][i-1]==ds[i-1]//2]
    if mode=="wrongcycle":
        if not full: raise Fail("control not applicable")
        flip=list(set(flip)^{random.choice(list(full))})
    if mode=="nohalf": flip=[]
    for i in flip:
        for t in full[i]: P.remove((i,t))
        P+=[(i,t) for t in half[i]]
    Z=A.sub[A.sig(a)][A.sum(t for _,t in P)]
    if Z!=sz: raise Fail("Z != sum z")
    if mode=="": 
        for i in range(1,g+1):
            tops=collections.Counter(t for j,t in P if j==i)
            assert max(tops.values())<=5 and 2<=sum(tops.values())<=5*k and (sum(tops.values())-n[i])%k==0
        use_=[0]*k
        for i,t in P: use_[t]+=1; use_[A.sub[t][A.e[i]]]+=1
        assert use_==list(b) and len(P)==sum(a)
    return P

def zero_subset(A,pool):
    k=A.k; seen={(0,0):None}
    for i,z in enumerate(pool):
        for (c,s) in list(seen):
            if c<k:
                key=(c+1,A.add[s][z])
                if key not in seen: seen[key]=(i,(c,s))
        if (k,0) in seen: break
    key=(k,0); out=[]
    while key!=(0,0): i,key=seen[key]; out.append(i)
    return out
def egz_cut(A,nodes,z):
    k=A.k; by=collections.defaultdict(list)
    for u in nodes: by[z[u]].append(u)
    blocks=[]; pool=[]
    for v,l in by.items():
        while len(l)>=k: blocks.append(l[-k:]); del l[-k:]
        pool+=l
    while len(pool)>=2*k:
        idx=set(zero_subset(A,[z[u] for u in pool[:2*k-1]]))
        blocks.append([pool[i] for i in idx]); pool=[u for i,u in enumerate(pool) if i not in idx]
    if pool:
        assert len(pool)==k and A.sum(z[u] for u in pool)==0, "rest not a block"
        blocks.append(pool)
    return blocks
HC={}
def hall(A,zs):
    key=(tuple(A.ds),zs)
    if key in HC: return HC[key]
    k=A.k; assert A.sum(zs)==0
    y=[None]*k
    def go(n,uy,ud):
        if n==k: return True
        best=None
        for i in range(k):
            if y[i] is None:
                c=[a for a in range(k) if not(uy>>a&1) and not(ud>>A.sub[a][zs[i]]&1)]
                if best is None or len(c)<len(best[1]): best=(i,c)
                if not c: return False
        i,c=best
        for a in c:
            y[i]=a
            if go(n+1,uy|1<<a,ud|1<<A.sub[a][zs[i]]): return True
            y[i]=None
        return False
    assert go(0,0,0), "no Hall ordering"
    HC[key]=tuple(y); return HC[key]
def swap_repair(A,y,l,K):
    k=A.k; sub=A.sub; D=len(y); c=[0]*k; where=[set() for _ in range(k)]
    for i in range(D): d=sub[y[i]][l[i]]; c[d]+=1; where[d].add(i)
    for z0 in range(k):
        while c[z0]>K:
            i=next(iter(where[z0]))
            for t in range(10**6):
                j=random.randrange(D); d1=sub[y[j]][l[i]]; d2=sub[y[i]][l[j]]
                if c[d1]<K-1 and c[d2]<K-1: break
            w=sub[y[j]][l[j]]
            c[z0]-=1; c[w]-=1; where[z0].discard(i); where[w].discard(j)
            y[i],y[j]=y[j],y[i]; c[d1]+=1; c[d2]+=1; where[d1].add(i); where[d2].add(j)
    assert max(c)<=K

def prepare(par):
    n=len(par); par=np.array(par); child=np.arange(1,n)
    deg=np.bincount(par[1:],minlength=n)+(np.arange(n)>0)
    adj=[[] for _ in range(n)]; col=[0]*n; P=par.tolist()
    for i in range(1,n): adj[i].append(P[i]); adj[P[i]].append(i); col[i]=1-col[P[i]]
    return n,par,child,deg.tolist(),adj,col

def build(A,T,mode=""):
    n,par,child,deg,adj,col=T; k,g=A.k,A.g; m=n-1
    leaves=[u for u in range(n) if deg[u]==1]
    c=max(collections.Counter(adj[u][0] for u in leaves).values())
    L=math.log(32*k*k); W=n/k
    assert m>=max(5e4*k*L,576*g*k*math.log(16*g*k*k))
    Ns=np.array([n//k+(a<n%k) for a in range(k)]); Ms=Ns.copy(); Ms[0]-=1
    assert A.sig(Ns.tolist())==A.sig(Ms.tolist())
    case=5 if len(leaves)>=n/9 else 6
    if case==5:
        assert m>=144*c*k*math.log(8*k*k), "outside theorem"
        top=max((0,1),key=lambda t:sum(col[u]==t for u in leaves)); I=[u for u in leaves if col[u]==top]
    else:
        good=[u for u in range(n) if deg[u]==2 and all(deg[v]==2 for v in adj[u])]; I=[]
        for t in (0,1):
            used=bytearray(n); S=[]
            for u in good:
                if col[u]==t and not used[u] and not any(used[v] for v in adj[u]):
                    S.append(u); used[u]=1
                    for v in adj[u]: used[v]=1
            if len(S)>len(I): I=S
    q=len(I); assert q>=n/18
    inI=np.zeros(n,bool); inI[I]=True; I=np.array(I); out=~inI
    outE=child[out[child]&out[par[child]]]
    ni=-(-q//(4*g)); cls=np.zeros(q,int)
    if case==6:
        for i in range(1,g+1): cls[(i-1)*ni:i*ni]=i
        V=np.array([adj[u][0] for u in I]); V2=np.array([adj[u][1] for u in I])
        E=np.array(A.e)[cls]
    else: V=np.array([adj[u][0] for u in I])
    rng=np.random.default_rng(random.getrandbits(32))
    for tries in range(1,50*k+1):
        x=rng.integers(k,size=n)
        z=A.N[x[V]]
        if case==6: x[V2]=A.N[A.A[z,E]]       # z(v') = z + e_i
        N=Ns-np.bincount(x[out],minlength=k)
        M=Ms-np.bincount(A.A[x[outE],x[par[outE]]],minlength=k)
        D=math.sqrt((2.2 if case==5 else 3)*W*L); f=1 if case==5 else 2
        assert N.sum()==q and M.sum()==f*q
        flat=(abs(N-q/k)<=D+1).all() and (abs(M-f*q/k)<=D+1).all()
        sN,sM=A.sig(N.tolist()),A.sig(M.tolist()); zc=np.bincount(z*(g+1)+cls,minlength=k*(g+1)).reshape(k,g+1)
        sz=A.sig(zc.sum(1).tolist())
        if case==5:
            pat=(zc[:,0]>=q/(2*k)).all(); C=sz==A.sub[sN][sM]
        else:
            pat=(zc[:,0]>=.0374*W).all() and (zc[:,1:]>=W/(144*g)).all()
            lhs=A.add[A.mul(2,sz)][A.sum(A.mul(ni,A.e[i]) for i in range(1,g+1))]; C=lhs==A.sub[A.mul(2,sN)][sM]
        if flat and pat and (C!=(mode=="noC")): break
    else: raise Fail("no numbering with all three properties")
    N=N.tolist(); M=M.tolist(); xl=x.tolist(); Il=I.tolist(); zl=z.tolist(); cl=cls.tolist()
    zd=dict(zip(Il,zl)); free=collections.defaultdict(list)
    for u,zz,i in zip(Il,zl,cl): free[zz,i].append(u)
    Y=range(k)
    if case==5:
        s=min(N+M); assert s>0; a=[v-s for v in N]; b=[v-s for v in M]
        ys=[y for y in Y for _ in range(a[y])]; ls=[l for l in Y for _ in range(b[l])]; random.shuffle(ys)
        swap_repair(A,ys,ls,max(a)+max(b)+2); assert max(a)+max(b)+2<=4*math.sqrt(2.2*W*L)+6
        for y,l in zip(ys,ls): xl[free[A.sub[y][l],0].pop()]=y
    else:
        D=math.sqrt(3*W*L)
        s=min(min(N),min(v//2 for v in M))-6*g; assert s>0
        a=[v-s for v in N]; b=[v-2*s for v in M]
        assert min(a)>=6*g and max(a)<=2*D+2+6*g and min(b)>=12*g and max(b)<=3*D+3+12*g
        assert sum(a)==q-k*s>=6*g*k and sum(b)==2*sum(a)
        nn=[None]+[ni]*g
        P=pairs(A,a,b,nn,sz,mode)
        av=a[:]; 
        for i in range(1,g+1):
            T1=[t for j,t in P if j==i]; used=[0]*k; ys=[]
            for _ in range(len(T1)-1):
                y=random.choice([v for v in Y if used[v]<5 and av[v]>0]); used[y]+=1; av[y]-=1; ys.append(y)
            zsum=A.sig(np.bincount(z[cls==i],minlength=k).tolist())
            y=A.sub[A.add[zsum][A.sum(T1)]][A.sum(ys)]; ys.append(y); av[y]-=1; assert av[y]>=0
            swap_repair(A,ys,T1,13)
            for y,t in zip(ys,T1): xl[free[A.sub[y][t],i].pop()]=y
        T0=[t for j,t in P if j==0]; ys=[y for y in Y for _ in range(av[y])]; random.shuffle(ys)
        K=max(av)+max(collections.Counter(T0).values())+2; assert K<=3.5*D+5.5+12*g
        swap_repair(A,ys,T0,K)
        for y,t in zip(ys,T0): xl[free[A.sub[y][t],0].pop()]=y
    nb=0
    for i in range(g+1 if case==6 else 1):
        rest=[u for (zz,j),v in free.items() if j==i for u in v]
        if len(rest)%k or A.sum(zd[u] for u in rest): raise Fail("class %d leftover: size%%k=%d"%(i,len(rest)%k))
        for B in egz_cut(A,rest,zd):
            B.sort(key=lambda u:zd[u])
            for u,y in zip(B,hall(A,tuple(zd[u] for u in B))): xl[u]=y
            nb+=1
    assert nb==s
    recount(A.ds,par,child,xl)
    return dict(n=n,c=c,case=case,q=q,tries=tries)

def recount(ds,par,child,x):
    """from the definition, coordinatewise; no use of the group tables"""
    x=np.array(x); k=int(np.prod(ds)); assert x.min()>=0 and x.max()<k
    coords=np.unravel_index(x,ds)
    edge=np.ravel_multi_index(tuple((c[child]+c[par[child]])%d for c,d in zip(coords,ds)),ds)
    for v in (np.bincount(x,minlength=k),np.bincount(edge,minlength=k)):
        assert v.max()-v.min()<=1, ("counts",v)

def whole(ds):
    A=G(ds); k,g=A.k,A.g; random.seed(7+k*10+g); np.random.seed(0)
    n=int(max(5e4*k*math.log(32*k*k),576*g*k*math.log(16*g*k*k)))+2+random.randrange(k)
    for name,f in [("path",lambda:path(n)),("legs7",lambda:legs(n,7)),("subdiv",lambda:subdivided(n,200)),
            ("comb_few",lambda:comb(n,9,1)),("comb_9th",lambda:comb(n,8,1)),("comb_leaves",lambda:comb(n,1,k-1)),("random",lambda:rand(n))]:
        t=time.time(); T=prepare(f()); r=build(A,T); print(ds,name,"CORDIAL",r,"%.0fs"%(time.time()-t),flush=True)
    T=prepare(path(n))
    for mode in ("noC","wrongcycle","nohalf","noparity"):
        out=collections.Counter()
        for _ in range(5):
            try: build(A,T,mode); out["built"]+=1
            except Fail as e: out["FAIL "+str(e)]+=1
            except (AssertionError,IndexError,ValueError) as e: out["FAIL "+type(e).__name__+" "+str(e)[:40]]+=1
        print(ds,"control",mode,dict(out),flush=True)

def pairs_bench():
    random.seed(3); tot=0; ctr={m:[0,0] for m in ("wrongcycle","nohalf","noparity")}
    gs=[[2,2],[2,2,2],[2,2,2,2],[2,2,2,2,2],[2,2,2,2,2,2],[3,3],[3,3,3],[2,4],[4,4],[2,2,3],[2,3],[3,2],[4],[6],[2],[3],[7],[5,5],[2,6],[6,6],[4,8],[2,3,5],[2,2,9],[8,8],[3,4],[5,4,3]]
    for ds in gs:
        A=G(ds); k,g=A.k,A.g
        for t in range(400):
            lo=12*g; b=[lo+random.choice([0,0,1,random.randrange(30)]) for _ in range(k)]
            if sum(b)%2: b[random.randrange(k)]+=1
            D=sum(b)//2
            a=[6*g]*k
            for _ in range(D-6*g*k): a[random.randrange(k)]+=1
            assert D>=6*g*k
            n=[None]+[random.randrange(5*k,9*k) for _ in range(g)]
            # (C): 2 sum z = 2 sig(N) - sig(M) - sum n_i e_i ; choose z-sum, then a adjusted to satisfy it
            sz=random.randrange(k); s=random.randrange(5)
            rhs=A.sub[A.sub[A.mul(2,A.sig([v+s for v in a]))][A.sig([v+2*s for v in b])]][A.sum(A.mul(n[i],A.e[i]) for i in range(1,g+1))]
            sols=[w for w in range(k) if A.mul(2,w)==rhs]
            if not sols: continue
            sz=random.choice(sols); pairs(A,a,b,n,sz); tot+=1
            for m in ctr:
                try: pairs(A,a,b,n,sz,m); ctr[m][1]+=1
                except Fail as e:
                    if "applicable" not in str(e): ctr[m][0]+=1
    print("pairs: cases where (C) can hold",tot,"in",len(gs),"groups, all right; controls [failed, passed]",ctr)

def small():
    for n in (4,5,6):
        bad=True
        for x in itertools.product(range(4),repeat=n):
            v=[x.count(a) for a in range(4)]; e=[[x[i]^x[i+1] for i in range(n-1)].count(a) for a in range(4)]
            if max(v)-min(v)<=1 and max(e)-min(e)<=1: bad=False; break
        print("path of",n,"nodes, Z2xZ2:","NOT cordial" if bad else "cordial")

if __name__=="__main__":
    if sys.argv[1]=="pairs": pairs_bench()
    elif sys.argv[1]=="small": small()
    else:
        for a in sys.argv[2:]: whole([int(v) for v in a.split(",")])
