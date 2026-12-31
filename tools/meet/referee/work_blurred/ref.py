# referee A: own implementation of WRITEUP (W) and CONSTANT (K) constructions
import random, math, sys
from collections import defaultdict

def tree(kind,n,D,rng):
    E=[]
    if kind=='random':
        deg=[0]*n; av=[0]
        for v in range(1,n):
            i=rng.randrange(len(av)); u=av[i]; E.append((u,v)); deg[u]+=1; deg[v]=1
            if deg[u]>=D: av[i]=av[-1]; av.pop()
            if deg[v]<D: av.append(v)
    elif kind=='path': E=[(v-1,v) for v in range(1,n)]
    elif kind=='ary': E=[((v-1)//(D-1),v) for v in range(1,n)]   # most unbalanced colours
    elif kind=='comb':
        sp=n//3
        E=[(v-1,v) for v in range(1,sp)]+[((v-sp)%sp,v) for v in range(sp,n)]
    elif kind=='spider':
        L=n//D+1
        E=[(0 if v<=D else v-D,v) for v in range(1,n)]
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    assert len(E)==n-1 and max(map(len,adj))<=D, (kind,max(map(len,adj)))
    return E,adj

def cut(adj,s):
    n=len(adj); par=[-1]*n; order=[0]
    for v in order:
        for u in adj[v]:
            if u!=par[v]: par[u]=v; order.append(u)
    size=[1]*n
    for v in order[::-1][:-1]: size[par[v]]+=size[v]
    ch=[[u for u in adj[v] if u!=par[v]] for v in range(n)]
    alive=[True]*n; chunk=[-1]*n; chunks=[]; parts=[]
    while size[0]>s:
        k=s; C=[]; p=0
        while k:
            v=0
            while True:
                big=[u for u in ch[v] if alive[u] and size[u]>k]
                if not big: break
                v=big[0]
            u=max((u for u in ch[v] if alive[u]),key=lambda u:size[u])
            st=[u]; got=[]
            while st:
                x=st.pop(); got.append(x); st+=[y for y in ch[x] if alive[y]]
            assert len(got)==size[u]<=k
            for x in got: alive[x]=False
            x=v
            while x>=0: size[x]-=len(got); x=par[x]
            C+=got; k-=len(got); p+=1
        for x in C: chunk[x]=len(chunks)
        chunks.append(C); parts.append(p)
    rest=[v for v in range(n) if alive[v]]
    col=[0]*n
    for v in order[1:]: col[v]=1-col[par[v]]
    return par,chunk,chunks,parts,rest,col

def blocks(lab,E,n,C):
    cnt=[0]*((n-2)//C+1)
    for a,b in E: cnt[(abs(lab[a]-lab[b])-1)//C]+=1
    sz=[min(C,n-1-j*C) for j in range(len(cnt))]
    return cnt,sz

def K_build(E,adj,D,s,rng,mode='ok'):
    n=len(adj); par,chunk,chunks,parts,rest,col=cut(adj,s)
    q=int(D*math.log(s))+1
    assert all(len(c)==s for c in chunks) and max(parts)<=q and len(rest)<=s
    later=[0]*len(chunks); inside=[0]*len(chunks); nb=[set() for _ in chunks]
    for a,b in E:
        i,j=chunk[a],chunk[b]
        if i==j:
            if i>=0: inside[i]+=1
            continue
        if i>=0 and j>=0: nb[i].add(j); nb[j].add(i)
        later[min(x for x in (i,j) if x>=0)]+=1
    assert max(later)<=q and min(inside)>=s-q and max(map(len,nb))<=s*D
    cls={}; byd=defaultdict(list)
    for i,c in enumerate(chunks):
        a=[v for v in c if col[v]==0]; b=[v for v in c if col[v]==1]
        if len(a)<len(b): a,b=b,a
        cls[i]=(a,b); byd[len(a)-len(b)].append(i)
    units=[]; un=[]
    for d,L in byd.items():
        rng.shuffle(L); free=[]
        for i in L:
            for t,j in enumerate(free):
                if j not in nb[i]: units.append((j,i)); free.pop(t); break
            else: free.append(i)
        assert len(free)<=s*D+1
        un+=free
    left=list(rest)+[v for i in un for v in chunks[i]]
    assert len(left)<=s*(s+1)*(s*D+1)+s
    return dict(q=q,chunk=chunk,cls=cls,units=units,left=left,par=par,col=col,chunks=chunks)

def K_label(B,n,s,order):
    M=len(B['units']); lab=[None]*n; unit=[-1]*n; side=[0]*n
    for a,u in enumerate(order):
        A,A2=B['units'][u]
        lo=B['cls'][A][0]+B['cls'][A2][1]; hi=B['cls'][A][1]+B['cls'][A2][0]
        assert len(lo)==s==len(hi)
        for r,v in enumerate(lo): lab[v]=a*s+r; unit[v]=u
        for r,v in enumerate(hi): lab[v]=n-1-a*s-r; unit[v]=u; side[v]=1
    for i,v in enumerate(B['left']): lab[v]=s*M+i
    assert sorted(lab)==list(range(n))
    return lab,unit,side

def K_check(E,B,n,D,s,order,C):
    lab,unit,side=K_label(B,n,s,order); slot=[0]*len(order)
    for a,u in enumerate(order): slot[u]=a
    q=B['q']; L0=s*(s+1)*(s*D+1)+s
    inner=[0]*((n-2)//C+1); conn=[]
    for x,y in E:
        ln=abs(lab[x]-lab[y]); u,v=unit[x],unit[y]
        if u<0 or v<0: continue
        a,b=slot[u],slot[v]
        if u==v:
            assert B['chunk'][x]==B['chunk'][y] and side[x]!=side[y]
            assert n-1-2*a*s-2*s<ln<=n-1-2*a*s
            inner[(ln-1)//C]+=1
        else:
            opp=side[x]!=side[y]; Y=a+b if opp else abs(a-b)
            if opp: assert n-1-Y*s-2*s+2<=ln<=n-1-Y*s
            else: assert Y*s-s<ln<Y*s+s
            conn.append((opp,u,v))
    worst=[0,0]
    for j,c in enumerate(inner):
        l=min(C,n-1-j*C)
        lo=l-q*l/s-6*s-2*len(B['left']); hi=l+6*s
        assert lo<=c<=hi,(j,c,lo,hi)
    return conn,lab

# ---- densities on integer grid: groups are [start,start+len) ----
def density(conn,iv,M,opp):
    d2=[0.0]*(6*M+10); off=2*M+2
    def trap(lo,P,Q,w):          # sum of U[0,P],U[0,Q] shifted by lo
        c=w/(P*Q)
        for t,sg in ((lo,1),(lo+P,-1),(lo+Q,-1),(lo+P+Q,1)): d2[t+off]+=sg*c
    for o,u,v in conn:
        if o!=opp: continue
        (a,P),(b,Q)=iv[u],iv[v]
        if opp: trap(a+b,P,Q,1.0)
        else: trap(a-b-Q,P,Q,1.0)
    f=[0.0]*(6*M+10); slope=val=0.0
    for i in range(len(d2)):
        val+=slope; f[i]=val; slope+=d2[i]
    if opp: return [f[off+y] for y in range(0,2*M+1)]
    return [f[off+y]+f[off-y] for y in range(0,M+1)]

def levels(M,conn,rng,g,mode='random'):
    iv=[(0,M)]*M; G=M; order=list(range(M)); groups=[(0,M)]; out=[]
    def sup(): return [max(density(conn,iv,M,o)) for o in (True,False)]
    out.append((G,sup()))
    while G>g:
        G2=math.ceil(G**0.75); new=[]
        for st,P in groups:
            k=P//G2; base,ex=divmod(P,k)
            us=order[st:st+P]
            if mode=='random': rng.shuffle(us)
            order[st:st+P]=us; pos=st
            for i in range(k):
                l=base+(i<ex); assert G2<=l<=2*G2
                new.append((pos,l))
                for u in order[pos:pos+l]: iv[u]=(pos,l)
                pos+=l
        groups=new; G=G2; out.append((G,sup()))
    for st,P in groups:
        us=order[st:st+P]; rng.shuffle(us); order[st:st+P]=us
    return order,iv,out,max(p for _,p in groups)

def final_bound(conn,order,n,s,M,q,fsup,width,C):
    slot={u:a for a,u in enumerate(order)}
    cnt=[0]*((n-2)//C+1)
    for o,u,v in conn:
        a,b=slot[u],slot[v]
        # max over r,r' gives a length range; count nominal block of the mid value
        L=n-1-(a+b)*s-s if o else abs(a-b)*s
        cnt[max(0,min((L-1)//C,len(cnt)-1))]+=1
    bound=sum(f*(C/s+2+2*width) for f in fsup)
    return max(cnt),bound

# ---------- WRITEUP ----------
def W_check(E,adj,D,s,C,rng,trials_S=True):
    n=len(adj); par,chunk,chunks,parts,rest,col=cut(adj,s)
    if len(rest)==s: chunk_extra=True
    N=len(chunks); q=int(D*math.log(s))+1
    order=list(range(N)); rng.shuffle(order)
    slot={c:k for k,c in enumerate(order)}; slot[-1]=N
    lab=[None]*n; P=Q=0; z=[0]*n; side=[0]*n
    for k,c in enumerate(order+[-1]):
        nodes=chunks[c] if c>=0 else rest
        a=[v for v in nodes if col[v]==0]; b=[v for v in nodes if col[v]==1]
        if len(a)<len(b): a,b=b,a
        lo,hi=(a,b) if P<=Q else (b,a)
        for v in lo: lab[v]=P; z[v]=P; P+=1
        for v in hi: lab[v]=n-1-Q; z[v]=Q; side[v]=1; Q+=1
        assert abs(P-Q)<=s
        assert all((k-1)*s/2<=z[v]<(k+2)*s/2 for v in nodes)
    assert sorted(lab)==list(range(n))
    inner=[0]*((n-2)//C+1); conn=[0]*len(inner); ws=21+6*C/s; maxS=0
    seen=defaultdict(set)
    for x,y in E:
        ln=abs(lab[x]-lab[y]); j=(ln-1)//C
        if chunk[x]==chunk[y]:
            inner[j]+=1
        else:
            conn[j]+=1
            # child = the one cut earlier
            cx,cy=chunk[x],chunk[y]
            A,Bc=(cx,cy) if (cx>=0 and (cy<0 or cx<cy)) else (cy,cx)
            seen[(j,slot[Bc])].add(slot[A])
    for (j,m),ks in seen.items():
        maxS=max(maxS,len(ks)); assert len(ks)<=ws
    for j,c in enumerate(inner):
        l=min(C,n-1-j*C)
        assert (l/s-4)*(s-q)<=c<=l+5*s,(j,c,l)
    cnt,sz=blocks(lab,E,n,C)
    return min(c/C for c,m in zip(cnt,sz) if m==C), max(c/C for c,m in zip(cnt,sz) if m==C), max(conn)/C, maxS, ws
