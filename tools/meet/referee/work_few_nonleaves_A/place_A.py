"""Referee A: sections 4.3, 5.2 and 5.3 (placing the sites) as one piece, scaled down. usage: python3 -I place_A.py [logS]
Kept from the text: every window of 5.2/5.3 in units of s, S, T (suppliers, extra nodes 1.40T..1.41T, z from .39T), residues mod 12,
order of the steps, both grids. Changed: T = 32 S (text 1024 S; 32 is the least power of two with R > 1.41 T); first
large scale 2^16 (u alone pays below 2^10); 3 suppliers per window; mu = 10; d in [.0114 S, .0137 S] (text S/1000), width of the z window .0112 S (text S/10^5)."""
import random,sys
import numpy as np
from collections import Counter,defaultdict
def make(kind,q,rng):
    adj=[[] for _ in range(q)]
    hubs=max(2,q//(1000 if kind=='fewhubs' else 60)); kind=kind.replace('few','')
    for v in range(1,q):
        if kind=='path': p=v-1
        elif kind=='star': p=0
        elif kind=='random': p=rng.randrange(v)
        elif kind=='binary': p=(v-1)//2
        elif kind=='spider': p=0 if v<=q//50 else v-q//50
        elif kind=='cat': p=v-1 if v<q//3 else rng.randrange(q//3)
        elif kind=='hubs': p=v-1 if v<2*hubs else rng.randrange(hubs)*2+1       # hubs of one colour on a path, many sites at each
        elif kind=='deephubs': p=rng.randrange(v)//2*2 if v%2 and v<2*hubs else (v-1 if v<2*hubs else rng.randrange(hubs)*2+1)
        elif kind=='legs14': p=v-1 if v%40 else rng.randrange(v)//40*40
        adj[v].append(p); adj[p].append(v)
    return adj
def bfs(adj,r):
    par={r:None}; o=[r]
    for x in o:
        for y in adj[x]:
            if y not in par: par[y]=x; o.append(y)
    return par,o
def smaller(adj,sites,A,rng,vs):
    """section 4.3; returns the smaller tree (dict of sets) and u,w,x"""
    u0=next(s for s in rng.sample(sorted(sites&A-{vs}),len(sites&A-{vs})))
    par,o=bfs(adj,u0); t=rng.choice(sorted(sites&A-{vs,u0})); pth=[t]
    while pth[-1]!=u0: pth.append(par[pth[-1]])
    u,w,x=pth[::-1][:3]
    need=set(sites)|{w,x}; span=set()
    for v in reversed(o):
        if v in need or v in span:
            span.add(v)
            if par[v] is not None: span.add(par[v])
    sadj={v:[y for y in adj[v] if y in span] for v in span}
    special=need|{v for v in span if len(sadj[v])>=3}; k=len(sites)-1; assert len(special)<=2*(k+3)-2
    T=defaultdict(set); kept=set(special); short=[]
    for s in special:
        for y in sadj[s]:
            p=[s,y]
            while p[-1] not in special: p.append(next(t for t in sadj[p[-1]] if t!=p[-2]))
            if (p[0],p[1])>(p[-1],p[-2]): continue
            inner=p[1:-1]; n=len(inner); m=max(0,(n-2)//12)
            if m:
                i=rng.randrange(1,n-12*m); inner=inner[:i]+inner[i+12*m:]; short.append((inner[i-1],inner[i]))
            assert len(inner)<=13
            q=[p[0]]+inner+[p[-1]]; kept|=set(inner)
            for a,b in zip(q,q[1:]): T[a].add(b); T[b].add(a)
    assert all(a not in special and b not in special and b in T[a] for a,b in short)
    par,o=bfs(adj,u0) if u0 in span else None
    ht={}; kids={}
    root=u0
    for v in reversed(o):
        kids[v]=[y for y in adj[v] if y!=par[v]]; ht[v]=max([ht[c]+1 for c in kids[v]],default=0)
    for v in list(kept):
        off=[y for y in kids[v] if y not in span]
        if len(off)%2:
            c=[y for y in off if ht[y]<=1]
            if c:
                c=c[0]; T[v].add(c); T[c].add(v)
                if len(kids[c])%2: l=kids[c][0]; T[c].add(l); T[l].add(c)
            else: assert all(ht[y]>=2 for y in off)
    h=len(T); assert h<=200*k and sum(map(len,T.values()))==2*h-2
    return T,u,w,x,len(short)
class Place:
    def __init__(s,T,A,S,P,rng):
        s.T=T;s.A=A;s.S=S;s.TT=32*S;s.P=P;s.rng=rng;s.num={};s.nset=set();s.len={};s.maxnb=0;s.a0=11*S//8;s.extra=set()
    def put(s,v,x,why):
        assert v not in s.num and x not in s.nset,("number twice",why)
        nb=[y for y in s.T[v] if y in s.num]
        for y in nb:
            d=abs(x-s.num[y]); assert d not in s.len,("length twice",why,d,s.len[d]); s.len[d]=(v,y)
        s.num[v]=x; s.nset.add(x); return nb
    def put_extra(s,v,mx):
        nb=[y for y in s.T[v] if y in s.num]; assert len(nb)<=mx,("neighbours",len(nb)); s.maxnb=max(s.maxnb,len(nb)); TT=s.TT
        for t in range(10000):
            if v in s.A: dep=s.rng.randint(-(-140*TT//100),141*TT//100)
            else: lo=-(-39*TT//100); dep=(lo+11)//12*12+12*s.rng.randrange(int(s.zw*s.S)//12)
            x=s.P-dep; ds=[abs(x-s.num[y]) for y in nb]
            if x in s.nset or len(set(ds))<len(ds) or any(d in s.len for d in ds): continue
            s.extra.add(v); s.tries=max(getattr(s,'tries',0),t+1); return s.put(v,x,'extra')
        raise AssertionError("no room for an extra node")
    def close(s,new,mx):
        cnt=Counter(); st=[]
        for v in new:
            for y in s.T[v]:
                if y not in s.num: st.append(y)
        n=0
        while st:
            y=st.pop()
            if y in s.num or sum(z in s.num for z in s.T[y])<2: continue
            s.put_extra(y,mx); n+=1; st+=[z for z in s.T[y] if z not in s.num]
        return n
CACHE={}
def provisional(T,sup):
    """5.2: leaves on both grids, everything doubled; the same for every tree, so kept"""
    key=(T,str(sorted(sup.items())))
    if key in CACHE: return CACHE[key]
    lo=np.zeros(3*T+2,np.int8); hi=np.zeros(3*T+2,np.int8); paid=np.zeros(3*T+1,np.int8)
    paid[0]+=1; paid[2]+=1; j=np.arange(1,2**11); j=j[j!=2]; paid[j]+=1; hi[j]+=1            # edges uw, wx; leaves at u
    s=2**10
    while s<=T:
        for side in(0,1):
            a,b=((2*s,3*s),(3*s,4*s if s<T else 3*s+1))[side]; ps=np.array(sorted(sup[s][side],reverse=True) if s>=2**16 else [side])
            for g in(0,1):
                j=np.arange(a+(a+g)%2,b,2)
                if len(j)==0: continue
                run_=-(-len(j)//len(ps)); d=j-2*ps[np.arange(len(j))//run_]; assert (np.diff(d)>0).all()
                paid[j]+=1; (hi if side==0 else lo)[d]+=1
        s*=2
    assert (paid==1).all() and lo.max()<=1 and hi.max()<=1
    assert np.flatnonzero(lo)[-1]<2*1.42*T and np.flatnonzero(hi)[-1]<2*1.42*T
    CACHE.clear(); CACHE[key]=(lo,hi,3*T-1); return CACHE[key]
def run(kind,q,frac,rng,logS,order=True,mod=True,mu=10,zw=.0112,spread=False):
    S=2**logS; T=32*S; a0=11*S//8; R=3*T//2-2*a0; P=2**45
    adj=make(kind,q,rng); par,o=bfs(adj,0); col={}
    for v in o: col[v]=0 if par[v] is None else 1-col[par[v]]
    V=set(rng.sample(range(q),int(frac*q))); pile={v:int(1000*rng.paretovariate(1.1)) for v in V}; vs=max(V,key=lambda v:pile[v])
    c=Counter(col[v] for v in V-{vs}).most_common(1)[0][0]; A={v for v in range(q) if col[v]==c}
    tree,u,w,x,nshort=smaller(adj,V,A,rng,vs); k=len(V)-1; h=len(tree); Asites=V&A-{vs}
    p=Place(tree,A,S,P,rng); p.zw=zw; p.put(u,0,'u'); p.put(w,P,'w'); p.put(x,1,'x'); seeds=3
    assert p.close([u,w,x],9)==0
    # step 1
    W=sorted((pile[v] for v in Asites),reverse=True); G=3; group=[]
    for j in range(G):
        assert len(p.num)<=2*(3+8*j)-1
        cand=sorted((v for v in Asites if v not in p.num),key=lambda v:-pile[v])[:8]; assert pile[cand[-1]]>=W[16*j+15]
        rng.shuffle(cand); bad=0
        for t in range(1000):
            d=int(.0114*S)//12*12+1+12*rng.randrange(int(.0023*S)//12)
            xs=[a0+i for i in(d,-d,2*d,-2*d)]+[P-a0+i for i in(d,-d,2*d,-2*d)]
            L=[abs(z-p.num[y]) for v,z in zip(cand,xs) for y in tree[v] if y in p.num]
            if len(set(L))==len(L) and not set(L)&set(p.len) and not set(xs)&p.nset: break
        else: raise AssertionError("no d")
        for v,z in zip(cand,xs): assert len(p.put(v,z,'group'))<=1; group.append(v)
        seeds+=8; p.close(cand,9); assert len(p.num)<2*seeds
    # places
    low=[];high=[1]; s=2**16; sup=defaultdict(lambda:([],[]))
    while s<=T:
        a=-(-154*s//1000); a+=(3-a)%12 if mod else 0; l=[a+(12 if mod else 1)*i for i in range(3)]; assert l[-1]<=.155*s
        b=-(-96*s//1000); hh=[b+i for i in range(3)]; assert hh[-1]<=.097*s; sup[s]=(l,hh); low+=l; high+=hh; s*=2
    low+=[a0+i for i in range(-mu,mu+1)]; high+=[a0-i for i in range(-mu,mu+1)]; m0=len(low)+len(high)
    # step 2
    L=k//(3*m0); pr,o=bfs(tree,u); size={}; rem=[]
    for v in reversed(o):
        size[v]=1+sum(size[y] for y in tree[v] if y!=pr[v])
        if size[v]>L: rem.append(v); size[v]=0
    assert len(rem)<=h/(L+1)
    rng.shuffle(rem)
    for v in rem:
        if v in p.num: continue
        seeds+=1; assert len([y for y in tree[v] if y in p.num])<=1
        p.put_extra(v,1); p.close([v],2)
    assert len(p.num)<2*seeds
    def comps():
        seen=set(); out=[]
        for v in tree:
            if v in p.num or v in seen: continue
            st=[v]; seen.add(v); C=[]
            while st:
                y=st.pop(); C.append(y); assert sum(z in p.num for z in tree[y])<=1
                for z in tree[y]:
                    if z not in p.num and z not in seen: seen.add(z); st.append(z)
            out.append(C)
        return out
    C=comps(); assert max(map(len,C))<=L
    good=[]
    for c in C:
        y=[v for v in c if v in Asites]
        if y:
            z=[v for v in y if any(t in p.num and t!=w for t in tree[v])]; good.append(rng.choice(z or y))     # worst case: a neighbour of depth z
    if len(good)<m0: return None
    nbz=lambda y:next((P-p.num[t] for t in tree[y] if t in p.num and t!=w),None)
    good.sort(key=lambda y:nbz(y) is None); cn=Counter(nbz(y) for y in good if nbz(y) is not None)
    if spread: rng.shuffle(good)
    else: good.sort(key=lambda y:-cn.get(nbz(y),0))
    ys=good[:m0]                    # prefer many sites at the same extra node
    free=[y for y in ys if nbz(y) is None]; tied=sorted((y for y in ys if nbz(y) is not None),key=nbz)
    pl=[('l',d) for d in low]+[('h',d) for d in high]; rng.shuffle(pl); give=list(zip(free,pl)); rest=pl[len(free):]
    if order: rest=sorted(d for s_,d in rest if s_=='l'),sorted((d for s_,d in rest if s_=='h'),reverse=True); rest=[('l',d) for d in rest[0]]+[('h',d) for d in rest[1]]
    give+=list(zip(tied,rest))
    for y,(sd,d) in give: assert len(p.put(y,d if sd=='l' else P-d,'place'))<=1; seeds+=1
    for y,_ in give: p.close([y],2)
    assert len(p.num)<2*seeds; comps()
    # every edge in the table of 5.3
    where=Counter()
    for dd,(a,b) in p.len.items():
        if b in A: a,b=b,a
        assert a in A and b not in A and (b==w or b in p.extra)
        small=dd<P/2; d=dd if small else P-dd; f=d/T
        if a in p.extra: ok=small and(1.40<=f<=1.41 if b==w else 1<=f<=1.03); where['extra-'+('w' if b==w else 'z')]+=1
        elif b==w: ok=f<.16; where['y-w']+=1
        else: ok=.29<=f<=.55; where['y-z']+=1
        assert ok,(a in p.extra,b==w,f)
    lo,hi,leaves=provisional(T,sup)
    for v,z in p.num.items():
        side,d=(lo,z) if z<P/2 else (hi,P-z); assert 2*d<len(side) and not side[2*d],("an input used twice",v)
    gone=0
    for dd in p.len:
        if dd>P/2:
            d=P-dd; assert 2*d<=3*T
            if d>1: gone+=1                               # the provisional leaf of this deficit is removed: once, as lengths differ
        else: assert dd<R
    short=sum(dd<P/2 for dd in p.len)
    tot_in=2*(2*(R+a0)+1); un_in=tot_in-len(p.num)-(leaves-gone); un_out=2*R-short
    assert 0<un_in+un_out<10*R
    # on both grids: used inputs - used outputs so far = nodes - edges placed, all ends
    top=2*(R+a0)+1
    for g in(0,1):                                            # 5.5: as many demanded inputs as outputs, on each grid
        I=sum(int((X[g:top:2]==0).sum()) for X in(lo,hi)); O=R
        if g==0: I+=gone-len(p.num); O-=short; assert I-O==1+len(p.len)-len(p.num); assert (h-len(p.num))+O==(h-1-len(p.len))+I
        else: assert I==O
    return dict(kind=kind,q=q,k=k,h=h,short=nshort,L=L,removed=len(rem),closed=len(p.num),extraA=len(p.extra&A),extraZ=len(p.extra-A),
        places=m0,tied=len(tied),mostAtOneZ=max(Counter(nbz(y) for y in tied).values(),default=0),maxnb=p.maxnb,tries=getattr(p,'tries',0),edges=dict(where),tasks_over_R=round((un_in+un_out)/R,2))
if __name__=='__main__':
    lg=int(sys.argv[1]) if len(sys.argv)>1 else 21; n=0
    for kind,q,fr in(('path',60000,.5),('path',60000,.1),('star',8000,.9),('random',30000,.5),('random',60000,.05),('binary',30000,.6),('spider',30000,.5),('cat',30000,.5),('hubs',20000,.9),('hubs',60000,.9),('deephubs',40000,.9),('legs14',60000,.3)):
        for seed in(1,2):
            r=run(kind,q,fr,random.Random(seed),lg); print(r if r else (kind,q,fr,"too few components for this small k")); n+=r is not None
    print("placements carried through:",n)
    for name,kw in(("as in the text",{}),("no order by z",dict(order=False)),("low suppliers in any residue",dict(mod=False))):
        f=Counter()
        for seed in range(12):
            try: f['ok' if run('fewhubs',60000,.9,random.Random(seed),lg,mu=150,zw=.0035,spread=True,**kw) else 'few components']+=1
            except AssertionError as e: f[str(e.args[0][0]) if e.args and isinstance(e.args[0],tuple) else str(e.args)[:60]]+=1
        print("control (mu 150, narrow z window),",name,":",dict(f))
