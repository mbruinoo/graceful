"""Referee A: build the order of SCALES.md Lemma 2 (Grinberg-Sevastyanov form of Steinitz), report max open edges/sqrt(s) and least window leaf share."""
import numpy as np, random, sys, math

def steinitz(V):
    """V: N x d, returns order with partial sums close to k*mean"""
    N,d=V.shape
    if N<=d+2: return list(range(N))
    W=V-V.mean(0); scale=np.abs(W).max(0); scale[scale==0]=1; W=W/scale
    A=np.hstack([W,np.ones((N,1))])
    lam=np.full(N,(N-d)/N); alive=np.ones(N,bool); removed=[]
    k=N
    while k>d+1:
        # sum lam = k-1-d over current set, then push to a vertex and drop a zero
        idx=np.nonzero(alive)[0]
        lam[idx]*=(k-1-d)/lam[idx].sum()
        frac=[i for i in idx if 1e-9<lam[i]<1-1e-9]
        pool=frac
        cur=pool[:d+2]; nxt=d+2
        while len(cur)>=d+2 and not (lam[idx]<=1e-9).any():
            M=A[cur].T
            u=np.linalg.svd(M)[2][-1]
            x=lam[cur]
            t=np.where(u>1e-12,(1-x)/np.where(u>1e-12,u,1),np.where(u<-1e-12,x/np.where(u<-1e-12,-u,1),np.inf)).min()
            x=np.clip(x+t*u,0,1); lam[cur]=x
            cur=[i for i,v in zip(cur,x) if 1e-9<v<1-1e-9]
            while len(cur)<d+2 and nxt<len(pool): cur.append(pool[nxt]); nxt+=1
        j=idx[np.argmin(lam[idx])]
        assert lam[j]<1e-6,(lam[j],k)
        alive[j]=False; removed.append(j); k-=1
    return list(np.nonzero(alive)[0])+removed[::-1]

def build(adj,P):
    n=len(adj); inP=set(P); leaf=[len(a)==1 for a in adj]
    order=[None]; 
    S=[v for v in range(n) if v not in inP]; tails=[]; stats=[]
    Cm=max(40*len(P),400)
    mark=[0]*n; stamp=0
    while len(S)>Cm:
        stamp+=1
        for v in S: mark[v]=stamp
        thr=max(1,int(math.sqrt(len(S))))
        seen=set(); pieces=[]; q=0
        for r in S:
            if r in seen: continue
            q+=1
            bfs=[(r,-1)]; seen.add(r)
            for v,p in bfs:
                for w in adj[v]:
                    if w!=p and mark[w]==stamp: seen.add(w); bfs.append((w,v))
            pend={}
            for v,p in reversed(bfs):
                g=[v]
                for w in adj[v]:
                    if w!=p and w in pend: g+=pend.pop(w)
                if len(g)>=thr or p<0: pieces.append(g)
                else: pend[v]=g
        V=np.array([[len(g),sum(leaf[v] for v in g),sum(mark[w]!=stamp for v in g for w in adj[v])] for g in pieces],float)
        o=steinitz(V)
        half=len(S)//2; first=[]; second=[]
        for i in o:
            g=pieces[i]
            if len(first)+len(g)<=half and not second: first+=g
            elif not second: c=half-len(first); first+=g[:c]; second+=g[c:]
            else: second+=g
        b=sum(mark[w]!=stamp for v in S for w in adj[v])
        stats.append((len(S),len(pieces),q,b))
        tails.append(second); S=first
    res=list(P)+S
    for t in reversed(tails): res+=t
    return res,stats,len(P)+len(S)

def measure(adj,res,start):
    n=len(adj); assert sorted(res)==list(range(n))
    leaf=[len(a)==1 for a in adj]; inS=[False]*n; op=0; worst=0; cum=[0]; 
    for s,v in enumerate(res,1):
        inside=sum(inS[w] for w in adj[v]); op+=len(adj[v])-2*inside; inS[v]=True
        cum.append(cum[-1]+leaf[v])
        if s>=start and s<n: worst=max(worst,op/math.sqrt(s))
    share=cum[n]/n; low=1; high=0
    for s in range(start,n+1):
        w=int(s**.75); x=(cum[s]-cum[s-w])/w; low=min(low,x); high=max(high,x)
    return worst,share,low,high

def path_of(adj,m):
    def far(a):
        par={a:-1}; q=[a]
        for v in q:
            for w in adj[v]:
                if w not in par: par[w]=v; q.append(w)
        return q[-1],par
    a,_=far(0); b,par=far(a); P=[b]
    while par[P[-1]]>=0: P.append(par[P[-1]])
    return P[:m]

def edges(n,E):
    a=[[] for _ in range(n)]
    for u,v in E: a[u].append(v); a[v].append(u)
    return a
def rnd(n,D=3):
    R=random.Random(1); deg=[0]*n; free=[0]; E=[]
    for v in range(1,n):
        i=R.randrange(len(free)); u=free[i]; E.append((u,v)); deg[u]+=1; deg[v]+=1
        if deg[u]>=D: free[i]=free[-1]; free.pop()
        free.append(v)
    return edges(n,E)
def binary(n): return edges(n,[((v-1)//2,v) for v in range(1,n)])
def comb(n,L):
    E=[];v=0;prev=None
    while v<n:
        if prev is not None: E.append((prev,v))
        prev=v; u=v; v+=1
        for _ in range(L):
            if v<n: E.append((u,v)); u=v; v+=1
    return edges(n,E)
def oneside(n):   # half a bare path, then a comb: all leaves far from the rest
    E=[(v-1,v) for v in range(1,n//2)]; v=n//2; prev=n//2-1
    while v<n:
        E.append((prev,v)); prev=v; v+=1
        if v<n: E.append((prev,v)); v+=1
    return edges(n,E)
def binpaths(n,C):   # binary top, long bare paths hanging below
    k=n//(C+1); E=[((v-1)//2,v) for v in range(1,k)]; v=k
    for u in range(k//2,k):
        p=u
        while v<n and (v-k)//(2*C)==u-k//2: E.append((p,v)); p=v; v+=1
    while v<n: E.append((v-1,v)); v+=1
    return edges(n,E)

n=int(sys.argv[1])
for name,adj in [('random deg<=3',rnd(n)),('random deg<=6',rnd(n,6)),('full binary',binary(n)),('comb legs 1',comb(n,1)),('comb legs 3',comb(n,3)),('half bare path + comb',oneside(n)),('binary with long paths',binpaths(n,20))]:
    for m in (10,n//50):
        P=path_of(adj,m); res,st,start=build(adj,P)
        w,sh,lo,hi=measure(adj,res,start)
        D=max(map(len,adj))
        print('%-24s n=%d m=%d D=%d: max open/sqrt s %.2f (from s=%d)  leaf share %.3f windows %.3f..%.3f  max pieces/sqrt|S| %.2f, max out/sqrt|S| %.2f, levels %d'%(name,n,len(P),D,w,start,sh,lo,hi,max(p/math.sqrt(a) for a,p,q,b in st),max(b/math.sqrt(a) for a,p,q,b in st),len(st)),flush=True)
