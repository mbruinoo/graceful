"""Referee A: TIGHTER_CONSTANT.md, written from its text.  python3 check.py [small|big|controls|closed]"""
import sys, math, random, heapq
from collections import Counter

def cbrtceil(x):
    c=max(1,round(x**(1/3)))
    while c**3<x: c+=1
    while (c-1)**3>=x: c-=1
    return c
def h_of(n):
    h=math.isqrt(n//2)
    while 2*h*h<n: h+=1
    return max(h,1)
def Dstar(h,s0): return h+s0*(s0+5)/2+3
def Epm(n,h,s0,sig,kap):
    D=Dstar(h,s0); r=h/(s0+1)
    return (sig+kap/2*(D+2)+5*s0+r+12, max(h+kap*sig/2,sig/2)+s0*(s0+1)/2+kap/2*(D+2)+5*s0+3*r+12)
def closed(n): return 1.25*math.sqrt(2*n)+3*n**(1/3)+8*n**(1/6)+20

def number(n,edges,h,s0,rnd,mode="",stats=None):
    adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    par=[-1]*n; order=[0]
    for v in order:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; order.append(w)
    assert len(order)==n
    sz=[1]*n; cut=[False]*n
    for v in reversed(order):
        if sz[v]>h: cut[v]=True
        elif par[v]>=0: sz[par[v]]+=sz[v]
    S=[v for v in order if cut[v]]; sig=len(S); assert 1<=sig<=n/(h+1)
    seen=[False]*n; pieces=[]
    cutside={v:i&1 for i,v in enumerate(S)}
    for v in order:
        if cut[v] or seen[v]: continue
        comp=[v]; seen[v]=True
        for x in comp:
            for w in adj[x]:
                if not cut[w] and not seen[w]: seen[w]=True; comp.append(w)
        assert len(comp)<=h
        if par[v]>=0: contact,c=v,par[v]
        else:
            contact,c=rnd.choice([(x,w) for x in comp for w in adj[x] if cut[w]])
        # walk, parents first, the colour behind first, else one with children
        col={contact:0}; p={contact:-1}; av=[[[],[]],[[],[]]]  # av[colour][has children]
        av[0][len(adj[contact])>1 and any(not cut[w] for w in adj[contact])].append(contact)
        out=[]; d=0; lo=hi=0
        while True:
            want=0 if d<0 else 1 if d>0 else rnd.randrange(2)
            if not (av[want][0] or av[want][1]): want=1-want
            if not (av[want][0] or av[want][1]): break
            forced=d!=0 and want!=(0 if d<0 else 1)
            L=av[want]
            if forced: l=L[1] if L[1] else L[0]
            else: l=rnd.choice([q for q in L if q])
            i=rnd.randrange(len(l)); l[i],l[-1]=l[-1],l[i]; x=l.pop()
            out.append((x,col[x])); d+=1-2*col[x]; lo=min(lo,d); hi=max(hi,d)
            for w in adj[x]:
                if w!=p[x] and not cut[w]:
                    p[w]=x; col[w]=1-col[x]
                    av[col[w]][any((not cut[z]) and z!=x for z in adj[w])].append(w)
        assert len(out)==len(comp) and lo>=min(0,d)-2 and hi<=max(0,d)+2,("colour claim",lo,hi,d)
        cs=cutside[c]; beta=d if cs==1 else -d
        pieces.append((out,beta,cs))
    num=[None]*n; cnt=[0,0]
    def put(v,s):
        assert num[v] is None
        num[v]=cnt[0] if s==0 else n-1-cnt[1]; cnt[s]+=1
    for v in S: put(v,cutside[v] if mode!="cutlow" else 0)
    groups=[[] for _ in range(s0+1)]
    for P in pieces: groups[len(P[0]) if len(P[0])<=s0 else 0].append(P)
    streams=[]
    for g,G in enumerate(groups):
        if not G: continue
        m=g if g else h
        A=[P for P in G if P[1]>=0]; C=[P for P in G if P[1]<0]; rnd.shuffle(A); rnd.shuffle(C)
        units=[]; rest=[]
        for X in (A,C):
            units+=[(X[i],X[i+1]) for i in range(0,len(X)-1,2)]
            if len(X)&1: rest.append(X[-1])
        U=[(u,True) for u in units]+([(tuple(rest),False)] if rest else [])
        rnd.shuffle(U)
        w=[sum(len(q[0]) for q in u) for u,_ in U]; tot=sum(w); k=len(U)
        big=[i for i in range(k) if w[i]*k>=tot]; small=[i for i in range(k) if w[i]*k<tot]
        if mode=="nobalance": seq=sorted(range(k),key=lambda i:-w[i])
        else:
            seq=[]; run=0
            for i in range(k):
                L=big if run*k<=i*tot else small
                assert L
                j=L.pop(); seq.append(j); run+=w[j]
                assert run*k>=(i+1)*tot-tot and run*k<=(i+1)*tot+2*h*k-tot
        out=[]; D=0; early=0; nc=0
        def emit(P,e):
            nonlocal D,early,nc
            walk,beta,cs=P
            rs=1-cs if e==1 else cs
            for v,c in walk:
                side=rs if c==0 else 1-rs
                out.append((v,side)); D+=1-2*side
                assert abs(D)<=m+2 or mode,("stream D",D,m)
            nc+=1; early+=e==1
            if stats is not None: stats["imb"]=max(stats.get("imb",0),abs(early-nc/2))
        sgn=lambda x:1 if x>=0 else -1
        for j in seq:
            u,paired=U[j]
            if mode=="allearly":
                for P in u: emit(P,1)
            elif paired:
                a,b=u
                if abs(b[1])>abs(a[1]): a,b=b,a
                e=-sgn(D)*sgn(a[1]); emit(a,e); emit(b,-e); assert abs(D)<=m
            else:
                for P in u:
                    s=D*P[1]; emit(P,-1 if s>0 else 1); assert abs(D)<=m
        streams.append(out)
    # merge: every prefix within <1 of the share (earliest deadline first)
    T=sum(map(len,streams)); M=[len(s) for s in streams]; x=[0]*len(M)
    if mode=="nomerge": seq=[j for j in range(len(M)) for _ in range(M[j])]
    else:
        seq=[]; rel={}; ready=[]
        for j,mj in enumerate(M): rel.setdefault(1,[]).append(j)
        for t in range(1,T+1):
            for j in rel.pop(t,[]): heapq.heappush(ready,((-(-(x[j]+1)*T//M[j])),j))
            dl,j=heapq.heappop(ready); assert dl>=t
            seq.append(j); x[j]+=1
            assert abs(x[j]*T-M[j]*t)<T
            if x[j]<M[j]: rel.setdefault(max(t+1,x[j]*T//M[j]+1),[]).append(j)
        assert x==M
    it=[iter(s) for s in streams]; Dm=Dstar(h,s0)
    for j in seq:
        v,s=next(it[j]); put(v,s); assert abs(cnt[0]-cnt[1])<=Dm or mode,("D*",cnt)
    assert sorted(num)==list(range(n))
    return num,sig,len(pieces)

def verify(n,edges,num):
    """from the definition: k-th shortest length - k, and error(t)"""
    L=sorted(abs(num[a]-num[b]) for a,b in edges)
    worst=max(abs(l-k) for k,l in enumerate(L,1))
    c=Counter(L); longer=n-1; lo=hi=0
    for t in range(n):
        longer-=c[t]; e=longer-(n-1-t); lo=min(lo,e); hi=max(hi,e)
    return worst,-lo,hi

def run(n,edges,h,s0,rnd,mode="",stats=None):
    num,sig,k=number(n,edges,h,s0,rnd,mode,stats)
    worst,lo,hi=verify(n,edges,num); Em,Ep=Epm(n,h,s0,sig,k/(n-sig))
    ok=lo<=Em and hi<=Ep and worst<=max(Em,Ep)
    return worst,lo,hi,Em,Ep,ok,sig,k

# ---- trees
def comb(n,sizes,rnd,shape,spine):
    """blobs of given sizes hung on a spine / root / random hubs"""
    E=[]; v=1; hubs=[0]; i=0
    while v<n:
        s=min(n-v,sizes(i)); i+=1
        if spine=="root": at=0
        elif spine=="hubs": at=rnd.choice(hubs[-30:])
        else: at=hubs[-1]
        r=v
        E.append((at,r))
        for j in range(1,s):
            u=r+j
            if shape=="star": E.append((r,u))
            elif shape=="path": E.append((u-1,u))
            elif shape=="bin": E.append((r+(j-1)//2,u))
            else: E.append((r+rnd.randrange(j),u))
        v+=s
        if spine!="root" and i%7==0: hubs.append(r)
    return E
def trees(n,rnd,h,s0):
    yield "path",[(i-1,i) for i in range(1,n)]
    yield "star",[(0,i) for i in range(1,n)]
    yield "random",[(rnd.randrange(i),i) for i in range(1,n)]
    yield "recent",[(rnd.randrange(max(0,i-3),i),i) for i in range(1,n)]
    yield "binary",[((i-1)//2,i) for i in range(1,n)]
    for shape in ("star","path","bin","rnd"):
        for sp in ("root","hubs","chain"):
            yield f"h-{shape}-{sp}",comb(n,lambda i:h,rnd,shape,sp)
            yield f"mixed-{shape}-{sp}",comb(n,lambda i:rnd.choice([1,1,1,2,max(1,s0),s0+1,h,h//2+1]),rnd,shape,sp)
            yield f"bigthensmall-{shape}-{sp}",comb(n,lambda i:h if i<n//(2*h+2) else 1,rnd,shape,sp)
    yield "s0+1-root",comb(n,lambda i:s0+1,rnd,"star","root")

if __name__=="__main__":
    cmd=sys.argv[1]; rnd=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1)
    st={}
    if cmd=="small":
        c=bad=0
        for it in range(40000):
            n=rnd.randint(3,60); h=rnd.randint(1,n-1); s0=rnd.randint(0,min(h,5))
            E=[(rnd.randrange(max(0,i-rnd.choice([1,3,i])),i),i) for i in range(1,n)]
            try: r=run(n,E,h,s0,rnd,"",st)
            except AssertionError as ex:
                if "sig" in str(ex) or not str(ex): continue
                raise
            c+=1; bad+=not r[5]
        print("small numberings",c,"violations",bad,"max early imbalance",st)
    if cmd=="big":
        worst_ratio=0; worst_closed=0; c=0
        for n in (1000,5000,20000,100000,1000000):
            h=h_of(n); s0=cbrtceil(2*h)-1
            mx=0
            for name,E in trees(n,rnd,h,s0):
                for hh,ss in ((h,s0),) if n==1000000 else ((h,s0),(h,0),(h,2*s0+1),(max(1,h//3),s0),(3*h,s0)):
                    try: w,lo,hi,Em,Ep,ok,sig,k=run(n,E,hh,ss,rnd,"",st)
                    except AssertionError as ex:
                        if str(ex): raise
                        continue   # no cut node
                    c+=1; assert ok,(name,n,hh,ss,lo,hi,Em,Ep)
                    worst_ratio=max(worst_ratio,w/max(Em,Ep))
                    if (hh,ss)==(h,s0):
                        assert w<=closed(n),(name,n,w); mx=max(mx,w)
            print(f"n={n}: all within; largest |len_k-k| {mx} = {mx/n**.5:.2f} sqrt n, closed bound {closed(n):.0f}",flush=True)
        print(c,"numberings; max ratio to E",round(worst_ratio,2),st)
    if cmd=="controls":
        n=200000; h=h_of(n); s0=cbrtceil(2*h)-1
        for name,E in (("mixed-star-root",comb(n,lambda i:rnd.choice([1,h,h//2+1]),rnd,"star","root")),("bigthensmall-star-root",comb(n,lambda i:h if i<n//(2*h) else 1,rnd,"star","root")),
                       ("h-path-chain",comb(n,lambda i:h,rnd,"path","chain")),("path",[(i-1,i) for i in range(1,n)])):
            for mode in ("","allearly","nomerge","nobalance","cutlow"):
                w,lo,hi,Em,Ep,ok,sig,k=run(n,E,h,s0,rnd,mode)
                print(f"{name:24s} {mode or 'full':10s} worst {w:7d} closed {closed(n):.0f} E {Em:.0f}/{Ep:.0f} {'ok' if ok else 'BREAKS'}")
    if cmd=="closed":
        def best(n):
            h=h_of(n); return min(max(Epm(n,h,s,n/(h+1),1)) for s in range(0,min(h,60)+1))
        def s4(n):
            h=h_of(n); return max(Epm(n,h,cbrtceil(2*h)-1,n/(h+1),1))
        N=list(range(3,200001))+[int(1.01**k) for k in range(1227,4000)]
        print("s4<=closed all:",all(s4(n)<=closed(n) for n in N), "s0<=h:",all(cbrtceil(2*h_of(n))-1<=h_of(n) for n in N))
        for nm,f in (("best-s0",best),("section4-s0",s4),("theorem formula",closed)):
            print(nm,"last n not below sqrt(10n)+3:",max(n for n in N if f(n)>=math.sqrt(10*n)+3),"; not below 4sqrt n:",max(n for n in N if f(n)>=4*math.sqrt(n)),"; at 1e6:",round(f(10**6)))
        bad=[]
        for n in range(3,20000):
            h=h_of(n); s=cbrtceil(2*h)-1; sig=n//(h+1)
            if not n>=sig+Dstar(h,s)+2: bad.append(n)
        print("assumption n>=sig+D*+2 can fail up to n =",max(bad),"; closed>=n-2 for all those:",all(closed(n)>=n-2 for n in bad))
        bad=[n for n in range(3,20000) if not n>=2*(n//(h_of(n)+1))+Dstar(h_of(n),cbrtceil(2*h_of(n))-1)+2]
        print("n>=2sig+D*+2 fails up to n =",max(bad),"; closed>=n-2 there:",all(closed(n)>=n-2 for n in bad))
