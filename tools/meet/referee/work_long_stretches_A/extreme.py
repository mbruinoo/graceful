# Referee A: sections 6.1-6.5 with the REAL constants (exact big integers) on extreme trees.
# Input: principal tree (adjacency) + which stretches are connections; lengths enter only through N and "connection or not".
import random
from math import isqrt
random.seed(5)
B0=10**1010;h0=10**2800;g=10**767;E=10**886;thinv=10**191
toy=False
C2=lambda x:x*(x-1)//2
def colour(adj,par):   # parities of the stretches: par[(u,v)]
    c={0:0};st=[0]
    while st:
        v=st.pop()
        for w in adj[v]:
            if w not in c: c[w]=c[v]^par[frozenset((v,w))]; st.append(w)
    return c
from extreme_trees import grid,tree,star,cat,rnd
def run(name,adj,conn,N):
    n=len(adj);m=n-1
    par={frozenset((v,w)):random.randint(0,1) for v in adj for w in adj[v]}
    col=colour(adj,par)
    # pieces
    pc={}
    for v in adj:
        if v in pc: continue
        pc[v]=v;st=[v]
        while st:
            x=st.pop()
            for w in adj[x]:
                if w not in pc and frozenset((x,w)) not in conn: pc[w]=v;st.append(w)
    size={};inc={}
    for v in adj: size[pc[v]]=size.get(pc[v],0)+1
    for e in conn:
        for v in e: inc[pc[v]]=inc.get(pc[v],0)+1
    leafs=[p for p in size if inc[p]==1]; assert len(leafs)>=2
    inner=min(leafs,key=lambda p:size[p])
    e=next(e for e in conn if any(pc[v]==inner for v in e))
    ri=next(v for v in e if pc[v]==inner); ro=next(v for v in e if v!=ri)
    # h
    lo,hi=1,isqrt(N)
    while lo<hi:
        mid=(lo+hi+1)//2
        if 10**7*mid*(mid+B0*m)<=N: lo=mid
        else: hi=mid-1
    h=lo;u=h+B0*m; assert h>=h0 and 99*N<=100*10**7*h*u
    deg={v:len(adj[v]) for v in adj}
    # outer
    La=B0*B0;ch,pr,co,last=grid(adj,ro,ri); out=list(co);assert 2*len(out)>=m+1
    assert all(len(ch[v])!=1 for v in ch)
    pos={v:La*c for v,c in co.items()}; assert len(set(pos.values()))==len(pos) and max(co.values())<=2*m+1
    sums=sorted(co[v]+co[pr[v]] for v in out if pr[v] is not None and v!=last); assert all(b>a for a,b in zip(sums,sums[1:]))
    pos[last]=10*La*m
    assert all(pos[v]+pos[pr[v]]+4*La*m<=pos[last]+pos[pr[last]] for v in out if pr[v] is not None and v!=last)
    L0=sum(pos[v]-pos[pr[v]] for v in out if pr[v] is not None)
    assert 10**4*L0>=La*m*m and L0<=12*La*m*m
    for tau in [1024*La+i*(32*m-1024)*La//50 for i in range(51)] if m>=32 else []:
        assert 10**7*La*sum(pos[v]-pos[pr[v]] for v in out if pr[v] is not None and pos[v]<=tau)>=tau*tau
    P0=h*h+h+2
    res=[]
    D=sum(2-deg[v] for v in out if col[v]==0); assert sum(2-deg[v] for v in out)==1 and abs(D)<=m+1
    tgt=P0+L0-C2(D);k=(1+isqrt(1+4*tgt))//2-3
    while not(k%3==2 and k*(k-1)>=tgt): k+=1
    assert u<=200*k and k<=4*u
    ex=k*(k-1)-tgt; assert 0<=ex<6*k
    a=min(ex,La*m); assert ex-a<=24*h
    P0+=ex-a;pos[last]+=a
    assert sum((2-deg[v])*(P0+pos[v]) for v in out)==k*(k-1)+C2(D) and P0<=h*h+25*h+2
    # inner (marked colour is the other one)
    ch,pr,co,_=grid(adj,ri,ro);inn=list(co)
    Di=sum(2-deg[v] for v in inn if col[v]==1);assert sum(2-deg[v] for v in inn)==1 and abs(Di)<=m+1
    L1=sum(E*(co[v]-co[pr[v]]) for v in inn if pr[v] is not None);assert L1<=3*E*m*m
    if k<=128*h:a=1
    else:
        a=-(-k//(2*h))
        while a%4!=1:a+=1
    d0=(a-1)//2; assert d0%2==0 and d0*h<=k and d0<=m and k-1-d0>=m
    R=k*(k-1)+C2(Di)-L1
    f=lambda l:(a*l)**2+a*l+d0+4*d0*k
    lo,hi=1,k
    while lo<hi:
        mid=(lo+hi+1)//2
        if f(mid)<R:lo=mid
        else:hi=mid-1
    l=lo;q0=a*l;M0=R-f(l);assert 1<=M0<=a*(2*q0+a+1) and h<=400*l and l<=129*h
    assert toy or 10*abs(q0-k)*thinv**2<=k
    assert 20*abs(q0-k)<=k
    if d0==0: r=M0;assert r<=2*l+2
    else:
        r=2-M0%2; tot=(M0-r)//2+2*k*d0; assert 2*k*d0<=tot and 10*tot<=41*k*d0 and k>60*8*g*m
    assert max(co.values())*E+q0+r<=q0+(13*k//10 if d0 else 31*k//10)-0*q0+q0
    X1=sum(deg[v] for v in adj if col[v]==0)   # parity claim
    assert (D+Di-1-X1)%2==0
    print(f"{name:34s} m={m:5d} pieces={len(size):4d} inner={len(inn):4d} k/u={float(k*10**6//u)/1e6:.4f} squares a={'1' if a==1 else '10^%d'%(len(str(a))-1)} l/h={float(l*1000//h)/1000} ok")
fs=frozenset
A=10**5610
for m in (3,4,5,30,31,32,33,40,500): # star: one long leg; all long; all long but one
    ed=star(m);al=[fs(e) for e in ed]
    run("star, one long leg",tree(ed),al[:1],A*m); run("star, all long",tree(ed),al,A*m); run("star, all but one long",tree(ed),al[1:],A*m)
for s in (2,10,200):
    ed=cat(s);al=[fs(e) for e in ed]
    run("cubic caterpillar, all equal",tree(ed),al,A*len(ed)); run("  middle stretch only",tree(ed),[al[2*(s//2)]],A*len(ed)); run("  one end leaf only",tree(ed),[al[-1]],A*len(ed)); run("  much longer",tree(ed),[al[0]],A**2*len(ed))
for _ in range(60):
    ed=rnd(random.choice((5,9,30,100,400)));al=[fs(e) for e in ed]
    run("random",tree(ed),random.sample(al,random.randint(1,len(al))),A*len(ed))
# second regime (many stretches, B0*m >> h, several squares and exceptions): explicit trees cannot have 10^1790 stretches,
# so the small constants B0=10^6, E=g=10, h about 6*10^6 are used; the order of sizes is the same.
toy=True;B0=10**6;E=g=10;h0=5*B0
for h_ in (5*B0+7,2*10**7):
    for kind in range(6):
        for m in (400,1500):
            ed=star(m) if kind==0 else cat(m//2) if kind==1 else rnd(m);m_=len(ed);al=[fs(e) for e in ed]
            N=10**7*(h_*(h_+B0*m_))+random.randrange(10**6)
            run(("toy star","toy caterpillar","toy random")[min(kind,2)],tree(ed),[al[0]] if kind%2 else random.sample(al,len(al)//3),N)
