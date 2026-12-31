# S1: end-to-end Lemma 11, written from the text of WEAVE_SHORT.md sections 3-4.
import random, sys, time, itertools
from collections import Counter, defaultdict
from lem10 import ST, ID, step, ZERO
import os
K=int(os.environ.get("KK","65")); TT=(K-5)//3; W=3**K; Q=(W-1)//2
MARKED=[3*i+2 for i in range(TT)]; MS=set(MARKED)
UNM=[j for j in range(K) if j not in MS]; TOP=list(range(K-5,K))
P3=[3**j for j in range(K+1)]
# ---------- Lemma 10 solver: greedy in the invariant set Wg, look-ahead on the last five digits
TR={}
def trans(s,d,m):
    key=(s,d,m); r=TR.get(key)
    if r is None:
        r=TR[key]=[(ID[ns],dr) for ns,_,dr in step(ST[s],*d,m)]
    return r
DIG=list(itertools.product(range(3),repeat=3))
def invariant():
    Wg=[set(range(len(ST))) for _ in range(3)]; ch=True
    while ch:
        ch=False
        for p in range(3):
            for i in list(Wg[p]):
                if any(not any(n in Wg[(p+1)%3] for n,_ in trans(i,d,p==2)) for d in DIG): Wg[p].remove(i); ch=True
    return Wg
WG=invariant(); assert ZERO in WG[0]
def digs(n,L):
    r=[]
    for _ in range(L): r.append(n%3); n//=3
    return r,n
LEM10=Counter()
def solve(a,b,h,rng):
    """digits low to high; returns x1 and the four direction vectors"""
    A,at=digs(a,K); B,bt=digs(b,K); H,ht=digs(h,K)
    goal=ID[(bt,at,ht,0,0,0,0)]
    memo={}
    def can(j,s):
        if j==K: return s==goal
        r=memo.get((j,s))
        if r is None:
            r=memo[j,s]=any(can(j+1,n) for n,_ in trans(s,(A[j],B[j],H[j]),j in MS))
        return r
    s=ZERO; X=[]; dirs=[]
    for j in range(K):
        opts=trans(s,(A[j],B[j],H[j]),j in MS)
        if j<K-5: opts=[o for o in opts if o[0] in WG[(j+1)%3]]
        else: opts=[o for o in opts if can(j+1,o[0])]
        if not opts: raise RuntimeError("Lemma10 dead end at digit %d"%j)
        s,dr=opts[rng.randrange(len(opts))]
        X.append(dr[0]); dirs.append(dr[1:])
    assert s==goal
    return X,dirs
def val(ds): return sum(d*P3[j] for j,d in enumerate(ds))
# ---------- base stages
def mark_low(x): return tuple((x//P3[j])%3 for j in MARKED)
def mark_sum(b): return tuple((-((b-Q)//P3[j]))%3 for j in MARKED)
class Stage:
    def __init__(s): s.tab={}; s.rem={}; s.add=[]   # tab: mark -> directions (tuple over all digits); rem: x->y
    def dirs(s,m): return s.tab.get(m,(1,)*K)
    def theta(s,x):
        d=s.dirs(mark_low(x)); y=0
        for j in range(K): y+=((x//P3[j]+d[j])%3)*P3[j]
        return y
    def inv(s,y):
        m=tuple(((y//P3[j])-1)%3 for j in MARKED); d=s.dirs(m); x=0
        for j in range(K): x+=((y//P3[j]-d[j])%3)*P3[j]
        return x
    def isbase_dirs(s,x,y):
        d=[]
        for j in range(K):
            e=(y//P3[j]-x//P3[j])%3
            if e==0: return None
            d.append(1 if e==1 else -1)
        if any(d[j]!=1 for j in MARKED): return None
        return tuple(d)
class Clash(Exception): pass
def pick_top(st,fixed,xplus,given_low,rng):
    """move: other end of the base edge at `fixed`, top five directions free.
       given_low: fixed is the low end x (we want y) else fixed is the high end y (we want x)."""
    m=mark_low(fixed) if given_low else tuple(((fixed//P3[j])-1)%3 for j in MARKED)
    if m in st.tab:
        d=st.tab[m]
        o=st.theta(fixed) if given_low else st.inv(fixed)
        if not (5*W<=9*(xplus+o)<13*W): raise Clash("directions already fixed")
        return o
    cands=list(itertools.product((1,-1),repeat=5)); rng.shuffle(cands)
    for c in cands:
        d=[1]*K
        for j,v in zip(TOP,c): d[j]=v
        o=0
        for j in range(K):
            o+=((fixed//P3[j]+(d[j] if given_low else -d[j]))%3)*P3[j]
        if 5*W<=9*(xplus+o)<13*W:
            st.tab[m]=tuple(d); return o
    raise RuntimeError("ITEM4 failure")
# ---------- clusters
class F:
    def __init__(s): s.n=0; s.adj=[]; s.ext=[]; s.cl=[]; s.col=[]; s.ncl=0
    def cluster(s,edges,n,ext,flip=0):
        base=s.n; adj=[[] for _ in range(n)]
        for u,v in edges: adj[u].append(v); adj[v].append(u)
        col=[None]*n; col[0]=flip; st=[0]
        while st:
            u=st.pop()
            for v in adj[u]:
                if col[v] is None: col[v]=1-col[u]; st.append(v)
        for i in range(n):
            s.adj.append([base+v for v in adj[i]]); s.ext.append(ext.get(i,0)); s.cl.append(s.ncl); s.col.append(col[i])
        s.n+=n; s.ncl+=1
    def deg(s,v): return len(s.adj[v])+s.ext[v]
    def check(s):
        assert sum(s.deg(v)-2 for v in range(s.n))==-1, "condition (1): %d"%sum(s.deg(v)-2 for v in range(s.n))
        assert sum(s.ext)==2*s.ncl-1
        assert all(s.deg(v)>=1 for v in range(s.n)) and any(s.deg(v)>=3 for v in range(s.n))
# ---------- section 4
def run(Fc,seed,c=7,side=None,verbose=False,extraU2=0):
    rng=random.Random(seed); Fc.check()
    sides=[[v for v in range(Fc.n) if Fc.col[v]==i] for i in (0,1)]
    def S(vs): return sum(Fc.deg(v)-2 for v in vs)
    valid=[i for i in (0,1) if sides[i] and S(sides[i])+1>=0]
    assert valid
    Xs=valid[0] if side is None else side
    assert Xs in valid
    X=sides[Xs]; Y=sides[1-Xs]; beta=S(X)+1
    dD={v:len(Fc.adj[v]) for v in range(Fc.n)}; ext=Fc.ext
    ends=sum(ext)
    nT1=beta+len(X)+5; nU1=len(X)+nT1-1
    nU2=len(Y)+beta+ends+5+extraU2; nT2=nU2+sum(dD[y]-1 for y in Y)
    # places (shares of w)
    cY=sum(Fc.deg(v)-2 for v in Y if Fc.deg(v)>=3); cX=sum(Fc.deg(v)-2 for v in X if Fc.deg(v)>=3)
    lX=[v for v in X if Fc.deg(v)==1]
    pl={}
    for y in Y: pl[y]=0.1
    if beta==1 and not lX:
        for y in Y:
            if Fc.deg(y)==1: pl[y]=0.1*cY/(1+cY)
    for x in X:
        if beta>=2: pl[x]=0.5+0.1*beta/(beta-1)
        elif beta==1: pl[x]=0.8 if (Fc.deg(x)!=1) else 0.8-0.1/len(lX)
        else: pl[x]=0.8 if Fc.deg(x)!=1 else 0.5+0.3*cX/(1+cX)
    width=3**(K-c)
    def around(sh): return int(sh*10**12)*W//10**12 + rng.randrange(-(width//2),width//2+1)
    leaves=[v for v in range(Fc.n) if Fc.deg(v)==1]
    ell=leaves[rng.randrange(len(leaves))]
    pos={v:around(pl[v]) for v in range(Fc.n)}
    T1=[around(0.3) for _ in range(nT1)]
    # (E): leaf ell has coefficient -1
    rest=sum((Fc.deg(v)-2)*(pos[v]-(Q if v in set(X) else 0)) for v in range(Fc.n) if v!=ell)+beta*(beta-1)//2
    pos[ell]=rest+(Q if Fc.col[ell]==Xs else 0)
    # (E1)
    tot=sum(pos[x] for x in X)+sum(T1)-Q
    h=tot/1; hsh=(tot*10**12//(W*nU1))/1e12
    U1=[around(hsh) for _ in range(nU1-1)]; U1.append(tot-sum(U1))
    # (E2)
    base=sum((Fc.deg(x)-1)*pos[x] for x in X)+sum(T1)-sum(U1)+sum((dD[y]-1)*pos[y] for y in Y)-beta*Q
    rho=(base*10**9//W/1e9+0.5*(nU2-nT2))/(nU2+nT2)
    if abs(rho)>=0.09:
        if extraU2>10**6: raise RuntimeError("rho")
        return run(Fc,seed,c,side,verbose,extraU2*2+20+nU2)
    U2=[around(0.5-rho) for _ in range(nU2)]; T2=[around(0.5+rho) for _ in range(nT2-1)]
    T2.append(base+sum(U2)-sum(T2))
    info=dict(nodes=Fc.n,cl=Fc.ncl,beta=beta,X=len(X),Y=len(Y),T1=nT1,U1=nU1,T2=nT2,U2=nU2,rho=round(rho,3),h=round(hsh,3),
      drift_leaf=round((pos[ell]-int(pl[ell]*10**12)*W//10**12)/W,4),drift_U1=round(U1[-1]/W-hsh,4),drift_T2=round(T2[-1]/W-0.5-rho,4))
    # range of the three computed places
    info['lowU1']=round(U1[-1]/W,3); info['T2']=round(T2[-1]/W,3); info['ell']=round(pos[ell]/W,3)
    # distinctness in each row
    r1=[pos[x] for x in X]+T1+U1+[Q]; r2=[pos[y] for y in Y]+T2+U2
    if len(set(r1))!=len(r1) or len(set(r2))!=len(r2) or not all(0<=p<W for p in r1+r2): raise RuntimeError("positions")
    px={x:pos[x] for x in X}; py={y:pos[y] for y in Y}
    S1,S2,S3=Stage(),Stage(),Stage(); ST3=(S1,S2,S3)
    def take(st,x,y):
        d=st.isbase_dirs(x,y); assert d is not None,"not a base edge"
        m=mark_low(x)
        if m in st.tab:
            if st.tab[m]!=d: raise Clash("directions")
        else: st.tab[m]=d
        if x in st.rem: raise Clash("edge taken twice")
        st.rem[x]=y
    def put(st,x,y): st.add.append((x,y))
    def move_low(st,x,xp):   # base edge at low x goes to low xp
        y=pick_top(st,x,xp,True,rng); take(st,x,y); put(st,xp,y)
    # ---- stage 1
    q_t=T1[0]
    assert S1.theta(Q)==W-1
    take(S1,Q,W-1)
    move_low(S1,q_t,Q)
    u1=list(U1); rng.shuffle(u1)
    for x in X: move_low(S1,px[x],u1.pop())
    for t in T1[1:]: move_low(S1,t,u1.pop())
    assert not u1
    # ---- stage 2
    for x in X:
        for v in Fc.adj[x]: put(S2,px[x],py[v])
    t1=list(T1); rng.shuffle(t1)
    for j in range(beta): put(S2,t1.pop(),W+j)
    u1=list(U1); rng.shuffle(u1)
    for x in X:
        if ext[x]==0: move_low(S2,px[x],t1.pop())
    for x in X:
        for _ in range(ext[x]-1): move_low(S2,u1.pop(),px[x])
    while t1: move_low(S2,u1.pop(),t1.pop())
    def move_high(st,y,yp):   # base edge at high y goes to high yp
        x=pick_top(st,y,yp,False,rng); take(st,x,y); put(st,x,yp)
    u2=list(U2); rng.shuffle(u2); t2=list(T2); rng.shuffle(t2)
    for y in Y: move_high(S2,py[y],u2.pop())
    while u2: move_high(S2,t2.pop(),u2.pop())
    delta=sum(dD[x] for x in X)
    assert len(u1)==delta==len(t2),(len(u1),delta,len(t2))
    for u in u1:
        y0=pick_top(S2,u,int(0.0*W)+ (5*W//9 - 0) ,True,rng) if False else None
        m=mark_low(u)
        assert m not in S2.tab
        while True:
            d=[1]*K
            for j in TOP: d[j]=rng.choice((1,-1))
            y0=0
            for j in range(K): y0+=((u//P3[j]+d[j])%3)*P3[j]
            if W//10<=y0<=9*W//10: break
        S2.tab[m]=tuple(d); take(S2,u,y0)
        move_high(S2,t2.pop(),y0)
    # ---- stage 3 (low coordinate x3 = p-beta)
    u2=list(U2); rng.shuffle(u2); t2=list(T2); rng.shuffle(t2)
    for j in range(1,beta+1): move_low(S3,u2.pop()-beta,-j)
    for y in Y:
        if ext[y]==0: move_low(S3,py[y]-beta,t2.pop()-beta)
    for y in Y:
        for _ in range(ext[y]-1): move_low(S3,u2.pop()-beta,py[y]-beta)
    while u2: move_low(S3,u2.pop()-beta,t2.pop()-beta)
    assert not t2
    # ---- protected marks (upper neighbours of U1, U2)
    prot=[set(),set(),set()]
    for u in U1: prot[0].add(mark_low(u))
    for p in U2:
        x=S2.inv(p); prot[1].add(mark_low(x)); prot[0].add(mark_low(x))
    for x,y in S2.add:
        if y in set(U2): prot[0].add(mark_low(x)); prot[1].add(mark_low(x))
    # ---- sums, Lemma 10'
    nsteps=0; npairs=0; dummies=0
    for si,st in enumerate(ST3):
        miss=Counter(x+y for x,y in st.rem.items()); exc=Counter(x+y for x,y in st.add)
        if si==0: miss[3*Q]-=1
        if si==1:
            for j in range(1,beta+1): miss[3*Q+j]+=1
        com=miss&exc; miss-=com; exc-=com
        al=list(miss.elements()); bl=list(exc.elements())
        assert len(al)==len(bl) and sum(al)==sum(bl),("totals stage",si+1,len(al),len(bl),sum(al)-sum(bl))
        for a in al: assert Q<=a and 18*a<54*Q+W, ("a range",si+1,a/W)
        for b in bl: assert 5*W<=9*b<13*W, ("b range",si+1,b/W)
        rng.shuffle(al); rng.shuffle(bl); npairs+=len(al)
        used=set(st.tab)|prot[si]
        for b in bl:
            m=mark_sum(b)
            if m in used: raise Clash("b mark")
            used.add(m)
        jit=W//2187
        steps=[]
        for a,b in zip(al,bl):
            n=max(2,(abs(a-b)*6)//W+2)
            pts=[a]
            for i in range(1,n):
                m=a+(b-a)*i//n+rng.randrange(-jit,jit)
                m=max(m,5*W//9+1+rng.randrange(jit)); m=min(m,13*W//9-1-rng.randrange(jit))
                pts.append(m)
            pts.append(b)
            for f,g in zip(pts,pts[1:]):
                assert 5*abs(f-g)<=W
                steps.append((f,g))
        pos_=[s_ for s_ in steps if s_[0]>=s_[1]]; neg=[s_ for s_ in steps if s_[0]<s_[1]]
        order=[]; part=0
        while pos_ or neg:
            s_=pos_.pop() if (pos_ and (part<=0 or not neg)) else neg.pop()
            part+=s_[0]-s_[1]; order.append(s_); assert 5*abs(part)<=W
        # small extra pairs, overlapping: open1, s1, open2, close1, s2, open3, close2, ...
        def pair():
            e=W+rng.randrange(-W//50,W//50); e2=e+rng.randrange(-W//50,W//50); return (e,e2)
        seq=[]; prev=None
        for s_ in order:
            p=pair(); dummies+=1
            seq.append(p)
            if prev: seq.append((prev[1],prev[0]))
            seq.append(s_); prev=p
        if prev: seq.append((prev[1],prev[0]))
        g=W+rng.randrange(-W//100,W//100); g1=g
        for f,f2 in seq:
            h=g+f-f2
            assert 2*W<=3*g<4*W and 2*W<=3*h<4*W, ("g range",g/W,h/W)
            nsteps+=1
            for attempt in range(60):
                Xd,D=solve(f,f2,h,rng); LEM10['calls']+=1
                x1=val(Xd); y2=f2-x1; y1=f-x1; x2=h-y1
                assert all(0<=z<W for z in (x1,y2,y1,x2))
                c_=val([(Xd[j]+D[j][0])%3 for j in range(K)])
                d=val([((y2//P3[j])-D[j][1])%3 for j in range(K)])
                c2=val([((x2//P3[j])+D[j][2])%3 for j in range(K)])
                d2=val([((y1//P3[j])-D[j][3])%3 for j in range(K)])
                u=d+y2-c_; v=x1+c_-d; u_=d2+y1-c2; v_=x2+c2-d2
                assert all(0<=z<W for z in (u,v,u_,v_))
                assert u+v==f2 and u_+v_==h
                six=[(x1,c_),(d,y2),(u,v),(x2,c2),(d2,y1),(u_,v_)]
                marks=[mark_low(e[0]) for e in six]
                assert marks[2]==mark_sum(f2) and marks[5]==mark_sum(h)
                # marks of (u,v),(u',v') are those of b and h: b may be on the list as a sum to be removed
                four=[marks[0],marks[1],marks[3],marks[4]]
                bad=len(set(four))<4 or any(m in used or m in (marks[2],marks[5]) for m in four)
                if not bad: break
                LEM10['retry']+=1
            else: raise Clash("separation")
            # (u,v) for an original b is already reserved in `used`; other b,h must be fresh
            if f2 not in bl and marks[2] in used: raise Clash("mark of f'")
            if h!=g1 and marks[5] in used: raise Clash("mark of h")
            for e in six: take(st,*e)
            for e in [(d,v),(u,c_),(d2,v_),(u_,c2),(x1,y1),(x2,y2)]: put(st,*e)
            used.update(marks)
            g=h
        assert g==g1
    info.update(pairs=npairs,steps=nsteps,dummies=dummies,changed=sum(len(s.rem)+len(s.add) for s in ST3))
    check(Fc,ST3,X,Y,px,py,beta,T1,U1,T2,U2,info)
    return info
# ---------- final check, independent of how the changes were made
def check(Fc,ST3,X,Y,px,py,beta,T1,U1,T2,U2,info):
    S1,S2,S3=ST3
    for i,st in enumerate(ST3):
        for x,y in st.rem.items():
            assert st.theta(x)==y and st.inv(y)==x, "removed edge is not in the base stage"
        # sums: (all base sums q..3q) - removed + added == needed
        d=Counter(x+y for x,y in st.add); d.subtract(Counter(x+y for x,y in st.rem.items()))
        d={k:v for k,v in d.items() if v}
        want={}
        if i==0: want={3*Q:-1}
        if i==1: want={3*Q+j:1 for j in range(1,beta+1)}
        assert d==want,("sums stage",i+1,len(d))
    # adjacency
    def idx(st):
        lo=defaultdict(list); hi=defaultdict(list)
        for x,y in st.add: lo[x].append(y); hi[y].append(x)
        removedhi={y for y in st.rem.values()}
        return lo,hi,removedhi
    I=[idx(s) for s in ST3]
    def lows(i,x):    # neighbours of low vertex x in stage i
        st=ST3[i]; lo,hi,rh=I[i]
        r=list(lo.get(x,()))
        if 0<=x<W and x not in st.rem: r.append(st.theta(x))
        return r
    def highs(i,y):
        st=ST3[i]; lo,hi,rh=I[i]
        r=list(hi.get(y,()))
        if 0<=y<W and y not in rh: r.append(st.inv(y))
        return r
    def up(v):
        r,n=v
        if r==0: return []
        if r==1: return [(0,y) for y in lows(0,n)]
        if r==2: return [(1,x) for x in highs(1,n)]
        return [(2,x+beta) for x in highs(2,n)]
    def down(v):
        r,n=v
        if r==0: return [(1,x) for x in highs(0,n)]
        if r==1: return [(2,y) for y in lows(1,n)]
        if r==2: return [(3,z) for z in lows(2,n-beta)]
        return []
    def valid(v):
        r,n=v
        return 0<=n<[W-1,W,W+beta,W][r]
    node={}
    for x in X: node[(1,px[x])]=x
    for y in Y: node[(2,py[y])]=y
    inX=set(X)
    Ts={(1,t):(0,2) for t in T1}; Ts.update({(1,u):(2,0) for u in U1}); Ts.update({(2,t):(0,2) for t in T2}); Ts.update({(2,u):(2,0) for u in U2})
    assert len(Ts)==len(T1)+len(U1)+len(T2)+len(U2) and not set(Ts)&set(node)
    def expect(v):
        if v in node:
            n=node[v]
            return (0,Fc.deg(n)) if n in inX else (len(Fc.adj[n]),Fc.ext[n])
        if v in Ts: return Ts[v]
        r,n=v
        if r==0: return (0,1)
        if r==3: return (1,0)
        return (1,1)
    touched=set(node)|set(Ts)
    for i,st in enumerate(ST3):
        for x,y in list(st.rem.items())+st.add:
            a={0:(1,x),1:(1,x),2:(2,x+beta)}[i]; b={0:(0,y),1:(2,y),2:(3,y)}[i]
            touched|={a,b}
    assert not up((0,W-1)) and not down((0,W-1)), 'W-1 still joined'
    touched.discard((0,W-1))
    for v in touched:
        assert valid(v),("vertex out of its row",v[0],v[1]/W)
        e=(len(up(v)),len(down(v)))
        assert e==expect(v),("degree",v[0],v[1]/W,e,expect(v),v in node,v in Ts)
    seen=set(); clusters_seen=set(); comps=Counter()
    members=defaultdict(set)
    for n in range(Fc.n): members[Fc.cl[n]].add(n)
    for s in touched:
        if s in seen: continue
        adj={}; st_=[s]; seen.add(s); vs=[s]
        while st_:
            v=st_.pop()
            nb=up(v)+down(v)
            if v[0]==0: nb=nb+[(0,W-2-v[1])]   # fan arc
            assert len(nb)==len(set(nb)),"double edge"
            adj[v]=nb
            for u in nb:
                assert valid(u),("invalid neighbour",u[0],u[1]/W)
                if u not in seen: seen.add(u); vs.append(u); st_.append(u)
            assert len(vs)<20*len(touched)+10**5
        nedges=sum(len(a) for a in adj.values())//2
        assert nedges==len(vs)-1,("cycle",nedges,len(vs))
        ns={node[v] for v in vs if v in node}
        strands=sum(1 for v in vs if v[0]==3)
        if not ns:
            assert strands==2 and max(len(a) for a in adj.values())<=2,("arc",strands)
            comps['arc']+=1; continue
        cl={Fc.cl[n] for n in ns}
        assert len(cl)==1,"two clusters meet"
        c=cl.pop(); assert ns==members[c] and c not in clusters_seen; clusters_seen.add(c)
        # cluster edges present, and each other branch at v ends in exactly one strand
        at={n:v for v,n in node.items() if n in ns}
        nodeverts=set(at.values())
        for n in ns:
            v=at[n]
            ce={at[m] for m in Fc.adj[n]}
            assert ce<=set(adj[v]),"cluster edge missing"
            br=[u for u in adj[v] if u not in ce]
            assert len(br)==Fc.ext[n]
            for b in br:
                stack=[(b,v)]; got=0
                while stack:
                    u,par=stack.pop()
                    assert u not in nodeverts,"strand runs into a node"
                    got+=u[0]==3
                    stack.extend((z,u) for z in adj[u] if z!=par)
                assert got==1,("branch with %d strands"%got)
        assert strands==sum(Fc.ext[n] for n in ns)
        comps['cluster']+=1
    assert comps['cluster']==Fc.ncl
    info['arcs_checked']=comps['arc']; info['checked_vertices']=len(seen)
# ---------- sets F
def path_edges(a,b,length,n):
    prev=a; E=[]
    for i in range(length-1): E.append((prev,n)); prev=n; n+=1
    E.append((prev,b)); return E,n
def spider(legs,extc=0,legleaf_ext=()):
    """centre 0 with short stretches of the given lengths to leaves; extc long stretches at the centre"""
    E=[]; n=1
    for L in legs:
        leaf=n; n+=1
        e,n=path_edges(0,leaf,L,n); E+=e
    return E,n,({0:extc} if extc else {})
def make(clusters,flips=None,rng=None):
    Fc=F()
    for i,(E,n,ext) in enumerate(clusters):
        Fc.cluster(E,n,ext,0 if flips is None else flips[i])
    return Fc
LEAF=([],1,{0:1})
def star(d): return ([],1,{0:d})
def double(d1,d2,L):  # two branch nodes joined by a short stretch of L edges
    E,n=path_edges(0,1,L,2); return (E,n,{0:d1-1,1:d2-1})
def tree_of(spec,flips=None): return make(spec,flips)
def cases():
    C={}
    C['two leaves only, all single']=make([LEAF,LEAF,star(3)],[0,0,1])
    C['two leaves only, all one side']=make([LEAF,LEAF,star(3)],[0,0,0])
    C['all clusters on one side, 8 of them']=make([star(5),star(4)]+[LEAF]*7,None)
    C['one side, big beta']=make([LEAF]*5+[star(4),star(3),star(3),star(3)][:2]+[LEAF],[0]*5+[1,1,0]) if False else make([star(6)]+[LEAF]*5,[1]+[0]*5)
    # out(D)=2: branch node with one short leaf
    br1=([(0,1)],2,{0:2}); br3=([(0,1),(1,2),(2,3)],4,{0:2})
    C['out(D)=2 clusters']=make([br1,br1,br3,br3,star(3),LEAF,LEAF,LEAF,LEAF,LEAF,LEAF] ,[0,1,0,1,0,0,1,0,1,0,1]) 
    C['X all degree 2, beta=1']=make([spider([2,2],1)])
    C['X all degree 2, beta=1, long']=make([spider([20,20],1)])
    C['short stretches of 20 edges']=make([spider([20,20,19],2),double(3,3,20),LEAF,LEAF,LEAF,LEAF,LEAF,LEAF],None)
    C['short stretches 20 and 21']=make([double(4,3,21),double(3,3,20),LEAF,LEAF,LEAF,LEAF,LEAF],[0,1,0,0,1,1,0])
    return C
def fit(Fc):
    """add single leaves or a single branch node until condition (1) holds"""
    s=sum(Fc.deg(v)-2 for v in range(Fc.n))
    while s>-1: Fc.cluster([],1,{0:1},0); s-=1
    if s<-1: Fc.cluster([],1,{0:1-s},0)
    return Fc
