# Both upper parts of section 4 from the edges: fan, centre, growing steps, rows 5.1/5.2, rows 5.3,
# strands brought by the turned lines of weave_B Lemma 2(b). Own code; narrow first width u.
import random
from l15 import P, dig, small

class Part:
    def __init__(s,start):
        s.A=[0,0]; s.F=0; s.side=start; s.adj=[]; s.up=[]; s.col=[]; s.par=[]; s.spec={}
        s.stages=0; s.row=[s.node(start)]; s.A[start]=1
    def node(s,c):
        s.adj.append([]);s.up.append(0);s.col.append(c);s.par.append(len(s.par)); return len(s.par)-1
    def fd(s,x):
        while s.par[x]!=x: s.par[x]=s.par[s.par[x]];x=s.par[x]
        return x
    def extend(s,m):                      # nodes added at the end of the present row (rows 5.3)
        for _ in range(m): s.row.append(s.node(s.side))
        s.A[s.side]+=m
    def stage(s,n2,E):
        c=s.side; n1=len(s.row); a=s.A[c]-n1; a2=s.A[1-c]
        new=[s.node(1-c) for _ in range(n2)]
        places=sorted(a+x+a2+y for x,y in E)
        assert places==list(range(s.F,s.F+len(E))),("places",places[0],s.F)
        for x,y in E:
            assert 0<=x<n1 and 0<=y<n2
            u,v=s.row[x],new[y]; s.adj[u].append(v); s.adj[v].append(u); s.up[v]+=1
            ru,rv=s.fd(u),s.fd(v); assert ru!=rv,"cycle"
            su,sv=s.spec.get(ru,0),s.spec.get(rv,0); assert not(su and sv),"two special joined"
            s.par[ru]=rv; s.spec[rv]=su|sv
        s.F+=len(E); s.A[1-c]+=n2; s.row=new; s.side=1-c; s.stages+=1
    def balanced(s):
        w=len(s.row); return s.F==(s.A[s.side]-w)+s.A[1-s.side]+(w-1)//2
    def mark(s,z):
        r=s.fd(z); assert not s.spec.get(r),"special twice"; s.spec[r]=z+1
    def plain(s,mp=None):
        w=len(s.row); s.stage(w,[(x,mp(x) if mp else P(x,w)) for x in range(w)])

# ---- sorting by turned lines ----
def line(p,j): d=p//3**j%3; return p-d*3**j
def turn_stages(w,j,base,t):
    """two or four plain stages turning the line (direction j, through base) by t"""
    out=[]
    for _ in range(t%3):
        def first(x,j=j,base=base):
            y=P(x,w)
            if line(x,j)==base:
                d=x//3**j%3
                y+= (((d-1)%3)-((d+1)%3))*3**j
            return y
        out+= [first, lambda x:dig(x,w,-1)]
    return out
def run_maps(x,ms):
    for m in ms: x=m(x)
    return x
def three_cycle(w,x,y,z):
    k=0
    while 3**k<w:k+=1
    g=[]; T=[x,y,z]
    def app(j,i,t):
        nonlocal T
        st=turn_stages(w,j,line(T[i],j),t); g.append((j,line(T[i],j),t)); T=[run_maps(a,st) for a in T]
    d0=[a%3 for a in T]
    if len(set(d0))==1: app(0,1,1); app(0,2,2)
    elif len(set(d0))==2:
        miss=(set(range(3))-set(d0)).pop()
        i=next(i for i in range(3) if d0.count(d0[i])==2 and line(T[i],0)!=line(T[[m for m in range(3) if d0.count(d0[m])==1][0]],0))
        app(0,i,miss-T[i]%3)
    assert len({a%3 for a in T})==3
    for j in range(1,k):
        for i in (1,2):
            t=(T[0]//3**j%3 - T[i]//3**j%3)%3
            if t: app(j,i,t)
    base=line(T[0],0); assert all(line(a,0)==base for a in T)
    t=(T[1]%3-T[0]%3)%3
    ms=[]
    for j,b,tt in g: ms+=turn_stages(w,j,b,tt)
    ms+=turn_stages(w,0,base,t)
    for j,b,tt in reversed(g): ms+=turn_stages(w,j,b,-tt%3)
    return ms
def bring(pt,need,side,rng,nothing=False):
    """plain stages so that strands of different arcs stand at the positions need, row of colour side"""
    w=len(pt.row)
    arcs={}
    for x,z in enumerate(pt.row):
        r=pt.fd(z)
        if not pt.spec.get(r): arcs.setdefault(r,[]).append(x)
    arcs={r:v for r,v in arcs.items() if len(v)==2}   # a piece with one strand ends in a leaf
    assert len(arcs)>=len(need),("arcs",len(arcs),len(need))
    src=[v[rng.randrange(len(v))] for v in rng.sample(list(arcs.values()),len(need))]
    cur=src[:]; ms=[]; settled=[]
    for i,p in enumerate(need):
        x=cur[i]
        if x!=p:
            z=next(a for a in range(w) if a not in (x,p) and a not in settled)
            st=three_cycle(w,x,p,z); ms+=st; cur=[run_maps(a,st) for a in cur]
        assert cur[i]==p; settled.append(p); assert cur[:i+1]==need[:i+1]
    n=len(ms); odd=(n%2)!=((side^pt.side)&1)
    ms+= ([P_(w),P_(w),P_(w)] if odd else [P_(w),lambda x:dig(x,w,-1)])
    for m in ms: pt.plain(m)
    assert pt.side==side
def P_(w): return lambda x:P(x,w)

def fan(start,u,pt=None):
    pt=Part(start); q=(u-1)//2
    for h in range(1,q+1):
        pt.stage(2*h,[(h-1+i,i) for i in range(h)]+[(i,h+i) for i in range(h)])
        E=[(i,h+1+i) for i in range(h)]+[(h+i,i) for i in range(h)]
        if h==q: E=[(P(x,u) ,x) for x in range(u) if x!=q]   # (upper,lower)
        pt.stage(2*h+1,E)
    assert pt.balanced(); return pt

def copies(E,g): return [(x*g+al,y*g+P(al,g)) for x,y in E for al in range(g)]
def grow(pt,u,d,case,g,rng):
    S,v,own,b,need=small(u,d,case)
    assert len(pt.row)==u*g
    bring(pt,[x*g+al for x in need for al in range(g)],pt.side if False else want_side[0],rng)
    for al in range(g): pt.mark(pt.row[v*g+al])
    vs=[pt.row[v*g+al] for al in range(g)]
    for n1,n2,E in S:
        assert len(pt.row)==n1*g; pt.stage(n2*g,copies(E,g))
    assert pt.balanced() and len(pt.row)==3*u*g
    return vs
want_side=[0]

def row51(pt,d,a,g,rng,side):
    w=len(pt.row); m=w//g; q=(m-1)//2; b=d-2-a
    own=[q+e*t for t in range(1,a//2+1) for e in (1,-1)]
    inv=lambda y:dig(y,m,-1)
    need=[q]+own+[inv(i) for i in range(b)]
    assert len(set(need))==d-1
    bring(pt,[x*g+al for x in need for al in range(g)],side,rng)
    vs=[pt.row[q*g+al] for al in range(g)]
    for z in vs: pt.mark(z)
    E=[(p,P(p,m)) for p in range(m) if p not in own]+[(q,P(p,m)) for p in own]+[(q,m+i) for i in range(b)]
    pt.stage((m+b)*g,copies(E,g))
    if b: pt.stage(w,copies([(p,P(p-b,m)) for p in range(b,m+b)],g))
    assert pt.balanced(); return vs
def row52(pt,d1,d2,g,rng,side):
    w=len(pt.row); m=w//g; q=(m-1)//2
    r=[q-4,q-1]; fixed=[q-3,q-2]; own=[]
    for ri,d in zip(r,(d1,d2)):
        own.append([ri+e*9*t for t in range(1,(d-3)//2+1) for e in (1,-1)])
    need=r+fixed+own[0]+own[1]
    assert len(set(need))==d1+d2-2 and all(0<=x<m for x in need)
    bring(pt,[x*g+al for x in need for al in range(g)],side,rng)
    v=[[pt.row[ri*g+al] for al in range(g)] for ri in r]
    for z in v[0]+v[1]: pt.mark(z)
    given={q-3:r[0],q-2:r[1]}
    for ri,o in zip(r,own):
        for p in o: given[p]=ri
    # p=q-3 -> w-4 goes to r1, p=q-2 -> w-6 goes to r2
    assert P(q-3,m)==m-4 and P(q-2,m)==m-6
    pt.stage(w,copies([(given.get(p,p),P(p,m)) for p in range(m)],g))
    assert pt.balanced(); return v
def row53(pt,g,rng):
    w=len(pt.row); m=w//g; q=(m-1)//2
    bring(pt,[x*g+al for x in (q,q+1) for al in range(g)],pt.side,rng)
    pt.extend(g)
    E=[(q,0)]+[(q+1+i,i) for i in range(q+1)]+[(i,q+2+i) for i in range(q)]+[(m,q+1)]
    pt.stage((m+1)*g,copies(E,g))
    pt.stage(w,copies([(p,P(p-1,m)) for p in range(1,m+1)],g))
    assert pt.balanced()

def final_check(pt,specials,w):
    """specials: list of (node, degree, colour)"""
    final=set(pt.row); comps={}
    for z in range(len(pt.adj)): comps.setdefault(pt.fd(z),[]).append(z)
    sp={z:(d,c) for z,d,c in specials}
    leaves=0
    used=set()
    for c in comps.values():
        s=[z for z in c if z in sp]; assert len(s)<=1
        lv=[z for z in c if z not in final and len(pt.adj[z])==1 and z not in sp]
        assert len(s)+len(lv)<=1,("two special in one piece",s,lv,fin,len(c),[(len(pt.adj[y]),pt.up[y]) for y in s+lv])
        fin=sum(z in final for z in c)
        if s: d,col=sp[s[0]]; assert pt.col[s[0]]==col,"side"; assert len(pt.adj[s[0]])+(s[0] in final)==d,("deg",len(pt.adj[s[0]]),d); assert fin==d
        elif lv: assert fin==1
        else: assert fin==2,("arc",fin)
        for z in c:
            if z not in sp and z not in lv: assert len(pt.adj[z])+(z in final)==2,("deg2",z,len(pt.adj[z]))
    return comps

def build(part2,u,w,Delta,cz,rng,growers,others,s):
    """colours: 0/1. growers: list of (d,colour) per step; leaf colour tau"""
    tau=0
    specials=[]; leafcols=[]
    q=(u-1)//2
    # fan: last row has colour of the centre
    pt=fan(cz,u)
    assert pt.side==cz
    z=pt.row[q]; pt.mark(z); specials.append((z,1,cz))
    pt.plain()
    g=1
    for d,c in growers:
        want_side[0]=c
        case='O' if c==tau else 'X'
        vs=grow(pt,u*g,0,0,0,rng) if False else None
        S=small(u,d,case)
        # g copies of the rows of width u
        need=S[4]
        bring(pt,[x*g+al for x in need for al in range(g)],c,rng)
        vs=[pt.row[S[1]*g+al] for al in range(g)]
        for y in vs: pt.mark(y)
        for n1,n2,E in S[0]:
            assert len(pt.row)==n1*g; pt.stage(n2*g,copies(E,g))
        assert pt.balanced()
        specials+=[(y,d,c) for y in vs]; g*=3
    assert len(pt.row)==w
    for o in others:
        if o[0]=='51':
            _,d,a,c,gg=o; vs=row51(pt,d,a,gg,rng,c); specials+=[(y,d,c) for y in vs]
        else:
            _,d1,d2,c,gg=o; v=row52(pt,d1,d2,gg,rng,c); specials+=[(y,d1,c) for y in v[0]]+[(y,d2,c) for y in v[1]]
    before=pt.F
    pw=1
    while pw<=w//9: pw*=3
    pw//=3
    rem=s
    while rem:
        while pw>rem: pw//=3
        row53(pt,pw,rng); rem-=pw
    assert pt.balanced()
    comps=final_check(pt,specials,w)
    return pt,specials,comps,pt.F-before
