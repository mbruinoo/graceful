# Theorem A and Theorem B of BOUND.md section 8, referee's own code
import random, math, sys, itertools
from collections import Counter
def want(k,n):  # counts of 0..n-1
    return [len(range(r,n,k)) for r in range(k)]
def wantlen(k,m): return [len([l for l in range(1,m+1) if l%k==r]) if m<2000 else (m//k+(1 if 1<=r<=m%k else 0)) for r in range(k)]
def hall(k,c,rng):
    """y,l permutations of Z_k with y_i-l_i=c_i (DFS, fewest options first)"""
    assert sum(c)%k==0 and len(c)==k
    while True:
        y=[None]*k; uy=[0]*k; ul=[0]*k; budget=[20000]
        def go(d):
            if d==k: return True
            budget[0]-=1
            if budget[0]<0: return False
            best=None
            for i in range(k):
                if y[i] is None:
                    o=[v for v in range(k) if not uy[v] and not ul[(v-c[i])%k]]
                    if best is None or len(o)<len(best[1]): best=(i,o)
                    if not o: return False
            i,o=best; rng.shuffle(o)
            for v in o:
                y[i]=v; uy[v]=1; ul[(v-c[i])%k]=1
                if go(d+1): return True
                y[i]=None; uy[v]=0; ul[(v-c[i])%k]=0
            return False
        if go(0): return y
def zsum(k,cnt):
    """k residues with multiplicities <= cnt adding to 0 mod k"""
    reach={(0,0):()}
    for r in range(k):
        for _ in range(min(cnt[r],k)):
            for (j,s),w in list(reach.items()):
                if j<k and (j+1,(s+r)%k) not in reach: reach[(j+1,(s+r)%k)]=w+(r,)
    return reach[(k,0)]   # KeyError would refute EGZ
def thmB(k,par,rng,tries=20):
    """par: parent list, par[0]=-1, par[v]<v"""
    n=len(par); m=n-1
    col=[0]*n
    for v in range(1,n): col[v]=col[par[v]]^1
    deg=[0]*n
    for v in range(1,n): deg[v]+=1; deg[par[v]]+=1
    leaves=[v for v in range(1,n) if deg[v]==1]
    assert 9*(len(leaves))>=n
    top=max((0,1),key=lambda a:sum(col[v]==a for v in leaves))
    I=[v for v in leaves if col[v]==top]; q=len(I); inI=bytearray(n)
    for v in I: inI[v]=1
    nb={v:par[v] for v in I}
    c=max(Counter(nb.values()).values())
    bound=max(7e4*k*math.log(32*k*k),180*c*k*math.log(8*k*k))
    st=Counter()
    W=want(k,n); WL=wantlen(k,m)
    for t in range(tries):
        x=[rng.randrange(k) for _ in range(n)]
        N=W[:]; M=WL[:]
        for v in range(n):
            if not inI[v]: N[x[v]]-=1
        for v in range(1,n):
            if not inI[v]:
                p=par[v]; a,b=(v,p) if col[v]==top else (p,v)
                M[(x[a]-x[b])%k]-=1
        assert sum(N)==q and sum(M)==q
        z=[x[nb[u]] for u in I]
        nz=Counter(z)
        if any(nz[r]<q/(2*k) for r in range(k)): st['pattern']+=1; continue
        D=math.sqrt(3*n*math.log(32*k*k)/k)
        if any(abs(v-q/k)>D+1 for v in N+M): st['flat']+=1; continue
        if (sum(z)+sum(l*M[l] for l in range(k))-sum(y*N[y] for y in range(k)))%k: st['C']+=1; continue
        s=min(N+M)
        if s<0: st['neg']+=1; continue
        A=[y for y in range(k) for _ in range(N[y]-s)]; B=[l for l in range(k) for _ in range(M[l]-s)]
        d=len(A); assert d==q-k*s and len(B)==d
        rng.shuffle(B)
        X=Counter((y-l)%k for y,l in zip(A,B))
        beta=max(max(N),max(M))-s
        if any(X[r]>2*beta+6*math.log(4*k) for r in X): st['chat']+=1
        if any(X[r]>nz[r] for r in X): st['match']+=1; continue
        pool=[[] for _ in range(k)]
        for u,zu in zip(I,z): pool[zu].append(u)
        for y,l in zip(A,B):
            u=pool[(y-l)%k].pop(); x[u]=y
        cnt=[len(p) for p in pool]
        assert sum(cnt)==k*s and sum(r*cnt[r] for r in range(k))%k==0
        cache={}; blocks=0
        while sum(cnt):
            w=Counter(zsum(k,cnt)); key=tuple(sorted(w.elements()))
            times=min(cnt[r]//w[r] for r in w)
            for _ in range(times):
                y=cache.get(key) if rng.random()<0.99 else None
                if y is None: y=cache[key]=hall(k,list(key),rng)
                for zi,yi in zip(key,y): x[pool[zi].pop()]=yi
                blocks+=1
            for r in w: cnt[r]-=times*w[r]
        assert blocks==s
        # recount from scratch
        nc=Counter(x); lc=Counter()
        for v in range(1,n):
            p=par[v]; a,b=(v,p) if col[v]==top else (p,v)
            lc[(x[a]-x[b])%k]+=1
        assert [nc[r] for r in range(k)]==W and [lc[r] for r in range(k)]==WL
        return True,t+1,dict(st),dict(n=n,q=q,c=c,above=m>=bound,d=d,s=s)
    return False,tries,dict(st),dict(n=n,q=q,c=c,above=m>=bound)
def tree(n,c,frac,rng,shape):
    """core of nc nodes, then leaves, c per chosen core node"""
    L=int(math.ceil(n*frac))
    hosts=(L+c-1)//c; nc=n-L
    par=[-1]
    for v in range(1,nc):
        par.append(v-1 if shape=='path' else rng.randrange(v))
    hs=list(range(nc)); rng.shuffle(hs)
    if hosts>nc: return None
    hs=hs[:hosts]
    for i in range(L): par.append(hs[i//c])
    return par
if __name__=="__main__":
    rng=random.Random(5)
    for k in [int(a) for a in sys.argv[1:]] or [3,4,5]:
        n0=7e4*k*math.log(32*k*k)
        for c,frac,shape in ((1,1/9,'path'),(k-1,1/9,'path'),(k-1,0,'rec')):
            n=int(n0)+2
            if frac==0: frac=c/(c+1)-0.001   # leaf-heavy: every core node carries c leaves
            par=tree(n,c,frac,rng,shape)
            print(k,c,shape,round(frac,3),thmB(k,par,rng,tries=20*k),flush=True)
