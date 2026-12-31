# referee A: whole trees, own builder and own final check
import sys,random,math,time
from rows import P,even_row,odd_row
from lemC import theta
from lemma3 import lemma3
class G:
    def __init__(s):
        s.side=[];s.idx=[];s.cnt=[0,0];s.edges=[];s.par=[]
    def node(s,side):
        s.side.append(side);s.idx.append(s.cnt[side]);s.cnt[side]+=1;s.par.append(len(s.par));return len(s.par)-1
    def find(s,a):
        p=s.par
        while p[a]!=a: p[a]=p[p[a]];a=p[a]
        return a
    def edge(s,a,b):
        s.edges.append((a,b));ra=s.find(a);rb=s.find(b);assert ra!=rb,'cycle';s.par[rb]=ra
class B:
    def __init__(s,g,k,side):
        s.g=g;s.k=k;s.w=3**k;s.q=s.w//2;s.cur=[g.node(side)];s.side=side
        w=s.w;s.Pt=[P(p,k) for p in range(w)];s.Pm=[P(p,k,-1) for p in range(w)]
    def stage(s,edges,n):
        g=s.g;ns=1-s.side;new=[g.node(ns) for _ in range(n)]
        for p,x in edges: g.edge(s.cur[p],new[x])
        s.cur=new;s.side=ns
    def plain(s,th): s.stage([(p,th[p]) for p in range(s.w)],s.w)
    def cluster(s,cs):
        th=theta(s.k);q=s.q;w=s.w;first=None;last=None
        for c in cs:
            if first is None: first=s.cur[q]
            last=s.cur[q]
            s.stage([(q,i) for i in range(c)]+[(p,c+th[p]) for p in range(w)],w+c)
            s.cur=s.cur[c:]
        return first,last
    def fan(s):
        q=s.q
        for h in range(1,q+1):
            s.stage([(h-1+i,i) for i in range(h)]+[(i,h+i) for i in range(h)],2*h)
            prev=s.cur
            if h<q: s.stage([(i,h+1+i) for i in range(h)]+[(h+i,i) for i in range(h)],2*h+1)
            else: s.stage([(s.Pt[x],x) for x in range(s.w) if x!=q],s.w)
    # routing
    def turn(s,j,p,t):
        m=3**j;line={p+(d-p//m%3)*m for d in range(3)}
        first,second=(s.Pt,s.Pm) if t==1 else (s.Pm,s.Pt)
        d1=1 if t==1 else -1
        th=list(first)
        for x in line: th[x]=first[x]+(((x//m%3-d1)%3)-((x//m%3+d1)%3))*m
        assert sorted(th)==list(range(s.w))
        s.plain(th);s.plain(second)
    def cycle3(s,x,y,z):
        k=s.k;t=[x,y,z];done=[]
        dig=lambda p,j:p//3**j%3
        def turn(j,p,d):
            m=3**j;done.append((j,p,d))
            for i in range(3):
                a=t[i]
                if a-dig(a,j)*m==p-dig(p,j)*m: t[i]=a+((dig(a,j)+d)%3-dig(a,j))*m
        d0=[dig(a,0) for a in t]
        if len(set(d0))==1:
            turn(0,t[1],1);turn(0,t[2],-1)
        elif len(set(d0))==2:
            i,j=[(i,j) for i in range(3) for j in range(i+1,3) if d0[i]==d0[j]][0];o=3-i-j
            miss=3-d0[i]-d0[o]
            a=i if t[i]//3!=t[o]//3 else j
            turn(0,t[a],1 if (d0[a]+1)%3==miss else -1)
        assert len({dig(a,0) for a in t})==3
        for j in range(1,k):
            for i in (1,2):
                diff=(dig(t[0],j)-dig(t[i],j))%3
                if diff: turn(j,t[i],1 if diff==1 else -1)
        assert len({a//3 for a in t})==1
        a,b,c=t
        last=(0,a,1 if dig(b,0)==(dig(a,0)+1)%3 else -1)
        seq=done+[last]+[(j,p,-d) for j,p,d in done[::-1]]
        for j,p,d in seq: s.turn(j,p,d)
    def route(s,want,n=None):
        """want: {current position: target}; then pad. n: exact number of stages (None: free);  parity fixes side if int 0/1 given as n=('side',x)"""
        cur=dict(want)   # token -> current
        pos={src:src for src in want};settled=set()
        items=list(want.items())
        for src,dst in items:
            x=pos[src]
            if x!=dst:
                z=next(z for z in range(s.w) if z!=x and z!=dst and z not in settled)
                mp={x:dst,dst:z,z:x}
                s.cycle3(x,dst,z)
                for a in pos: pos[a]=mp.get(pos[a],pos[a])
            settled.add(dst)
        assert all(pos[a]==want[a] for a in want)
    def pad(s,m):
        if m==0: return
        assert m>=2,m
        if m%2: s.plain(s.Pt);s.plain(s.Pt);s.plain(s.Pt);m-=3
        for _ in range(m//2): s.plain(s.Pt);s.plain(s.Pm)
def even_perm_fix(perm,swapA,swapB):
    seen=set();par=0
    for i in perm:
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=perm[j];l+=1
        par^=(l-1)&1
    if par: perm[swapA],perm[swapB]=perm[swapB],perm[swapA]
def build(T,k,seed,s0=None,verbose=False):
    """T: stretches [(u,v)], lost{node:c}, col, lam, z2, p2 flag"""
    rng=random.Random(seed);S,lost,col,z2,p2=T['S'],T['lost'],dict(T['col']),T['z2'],T['p2']
    lam=list(T['lam']);w=3**k;q=w//2
    adj={}
    for u,v in S: adj.setdefault(u,[]).append(v);adj.setdefault(v,[]).append(u)
    nn=len(adj);assert len(S)==nn-1
    pairs=[];case=[]
    if p2:
        z=[v for v in adj if len(adj[v])==1 and lost.get(v) and v!=z2][0]
        lv=[v for v in adj if len(adj[v])==1 and v not in (z,z2)];rng.shuffle(lv)
        held={v:([lv.pop()] if len(adj[v])==3 else []) for v in adj if len(adj[v])>1};assert not lv;centre=z
    else:
        centre,held,pairs,case=lemma3(adj,lost,col,z2,rng)
    # z2 stretch last
    order=sorted(range(len(S)),key=lambda i:(z2 in S[i]));S=[S[i] for i in order];lam=[lam[i] for i in order]
    m=len(S)
    sideof=lambda v:col[v]^col[centre]
    g=G();b=B(g,k,0);b.fan();assert b.side==0
    mark={};sumb=0;used_rows=[]
    def freearcs(exclude=()):
        cnt={}
        for p in range(w):
            r=g.find(b.cur[p]);cnt.setdefault(r,[]).append(p)
        special={g.find(n) for n in mark.values()}
        return [ps for r,ps in cnt.items() if r not in special and len(ps)==2]
    def special(v,positions,own,others,c,kind):
        nonlocal sumb
        """bring distinct arcs to positions, on v's side"""
        arcs=freearcs();rng.shuffle(arcs)
        src=[a[rng.randrange(2)] for a in arcs[:len(positions)]];assert len(src)==len(positions)
        b.route(dict(zip(src,positions)))
        need=(sideof(v)-b.side)%2
        b.pad(2+need)
        assert b.side==sideof(v)
    def doev(v,own,others,c,centre_now=False):
        nonlocal sumb
        a=len(own);bb=len(others)
        s1,n,s2,used=even_row(k,a,bb,c)
        if centre_now:
            # q is the free node of the fan
            need=sorted(used-{q})
        else:
            special(v,sorted(used),own,others,c,'even')
        mark[v]=b.cur[q]
        down={p for p,x in s1}
        for l,p in zip(own,[p for p in range(w) if p not in down]): mark[l]=b.cur[p]
        nxt={x for x,y in s2} if s2 else None
        b.stage(s1,n)
        if s2:
            vk={x for p,x in s1 if p==q}
            lv=[x for x in range(n) if x not in nxt and x not in vk];assert len(lv)==bb
            for l,x in zip(others,lv): mark[l]=b.cur[x]
            b.stage(s2,w)
        sumb+=bb
        used_rows.append(('even',len(adj[v]),a,bb,c))
    def docluster(v,centre_now=False):
        if not centre_now: special(v,[q],[],[],0,'cluster')
        u0,uH=b.cluster(CL[v])
        mark[('0',v)]=u0
        if uH!=u0: mark[('H',v)]=uH
        used_rows.append(('cluster',len(adj[v]),len(CL[v]),sum(CL[v])))
    CL=T['cl']
    def doodd(v,own,c):
        a=len(own);s1,n,s2,used=odd_row(k,a,c)
        special(v,sorted(used),own,[],c,'odd')
        mark[v]=b.cur[q]
        down={p for p,x in s1}
        for l,p in zip(own,[p for p in range(w) if p not in down]): mark[l]=b.cur[p]
        b.stage(s1,n);b.stage(s2,w);used_rows.append(('odd',len(adj[v]),a,0,c))
    own=lambda v:[l for l in held[v] if col[l]==col[v]]
    oth=lambda v:[l for l in held[v] if col[l]!=col[v]]
    c0=lost.get(centre,0)
    if centre in CL: docluster(centre,True)
    elif len(adj[centre])==1: doev(centre,[],[],c0,True)
    else: doev(centre,own(centre),[],c0,True)
    paired={x for p in pairs for x in p}
    todo=[v for v in held if v!=centre and v not in paired]+pairs;rng.shuffle(todo)
    for v in todo:
        if isinstance(v,tuple):
            r=[q-4,q-1];ds=[len(adj[x]) for x in v]
            ext=[[r[i]+t*9*d for d in range(1,(ds[i]-3)//2+1) for t in (1,-1)] for i in range(2)]
            leafpos=[[q-3]+ext[0],[q-2]+ext[1]]
            special(v[0],sorted(set(r+leafpos[0]+leafpos[1])),None,None,0,'pair')
            th={p:[b.Pt[p]] for p in range(w)}
            assert th[q-3]==[w-4] and th[q-2]==[w-6]
            th[q-3]=[];th[q-2]=[];th[r[0]].append(w-4);th[r[1]].append(w-6)
            for i in range(2):
                for p in ext[i]: y,=th[p];th[p]=[];th[r[i]].append(y)
                mark[v[i]]=b.cur[r[i]]
                for l,p in zip(own(v[i]),leafpos[i]): mark[l]=b.cur[p]
            b.stage([(p,y) for p in th for y in th[p]],w);used_rows.append(('pair',)+tuple(ds))
        else:
            c=lost.get(v,0)
            if v in CL: docluster(v)
            elif len(own(v))%2: assert c and not oth(v);doodd(v,own(v),c)
            else: doev(v,own(v),oth(v),c)
    lostfirst=sum(c for v,c in lost.items() if v!=z2);c2=lost.get(z2,0)
    # choose s
    N1=sum(lam)+sum(len(c)-1 for c in T['cl'].values())
    s=((N1-4*q*(q+1)-sumb)*pow(2,-1,w))%w
    if s0 is not None:
        d=(s0-s)%w;lam[-1]+=2*d;N1+=2*d;s=s0
    for _ in range(s):
        arcs=freearcs();rng.shuffle(arcs)
        # two different arcs to q, q+1
        b.route({arcs[0][0]:q,arcs[1][0]:q+1});b.pad(2)
        t=g.node(b.side);b.cur.append(t)
        b.stage([(q,0)]+[(q+1+i,i) for i in range(q+1)]+[(i,q+2+i) for i in range(q)]+[(w,q+1)],w+1)
        b.stage([(p,b.Pt[p-1]) for p in range(1,w+1)],w)
    U1=len(g.edges)
    # second part
    g2=G();b2=B(g2,k,0);b2.fan();z2node=b2.cur[q]
    if z2 in CL:
        z2u0,z2node=b2.cluster(CL[z2])
    else:
        z2u0=z2node
        s1,n,s2,used=even_row(k,0,0,c2);b2.stage(s1,n)
        if s2: b2.stage(s2,w)
    U=U1+len(g2.edges)
    N=N1+sum(lost.values())
    assert (N-U)%w==0,(N-U)%w
    R=(N-U)//w
    # walk
    def mkadj(G_):
        a={}
        for x,y in G_.edges: a.setdefault(x,[]).append(y);a.setdefault(y,[]).append(x)
        return a
    A1,A2=mkadj(g),mkadj(g2)
    def walk(A,start,stop):
        prev=None;n=0;x=start
        while x not in stop:
            nx=[y for y in A.get(x,[]) if y!=prev]
            if not nx: break
            assert len(nx)==1,'branch without mark'
            prev,x=x,nx[0];n+=1
        return n,x
    inv={n:(v[1] if isinstance(v,tuple) else v) for v,n in mark.items()}
    atH={n for v,n in mark.items() if isinstance(v,tuple) and v[0]=='H'}
    info={};arcs=[];done=set();byv={}
    for p in range(w):
        if p in done: continue
        L,e=walk(A1,b.cur[p],inv)
        if e in inv: byv.setdefault(inv[e],[]).append((p,L,e in atH))
        else:
            p2_=b.cur.index(e);assert p2_!=p and p2_<w;done.add(p2_);arcs.append((L,p,p2_))
    for v in adj:
        if v!=z2: assert len(byv.get(v,[]))==len(adj[v]),(v,len(byv.get(v,[])),len(adj[v]))
    stop={z2node}
    caps=[];zstr=None;done=set();last=b2.cur
    for p in range(w):   # p = position in row R = w-1-position in second part
        if p in done: continue
        L,e=walk(A2,last[w-1-p],stop)
        if e==z2node: zstr=(L,p)
        else:
            t=w-1-last.index(e);done.add(t);caps.append((L,p,t))
    assert len(caps)==q and zstr
    # shares
    rng.shuffle(arcs);rng.shuffle(caps)
    arcs_left=list(arcs);caps_left=list(caps)
    use={v:list(x) for v,x in byv.items()}
    def take(v,i):
        if v in CL and len(CL[v])>1 and len(adj[v])==2:
            wantH = (i==T['atH'][v])
            if T.get('swap'): wantH=not wantH
            j=[n for n,x in enumerate(use[v]) if x[2]==wantH][0]
            return use[v].pop(j)[:2]
        return use[v].pop()[:2]
    orig={id(S_):0 for S_ in S}
    share=[];tol=R//5;Lc=0;Fc=0
    for i,(u,v) in enumerate(S[:-1]):
        E=take(u,order[i]);E2=take(v,order[i]);cp=[caps_left.pop()];ar=[]
        F=E[1]+E2[1]+cp[0][0]+2*R;Lc+=lam[i]
        while Lc-Fc-F>R+tol:
            a=arcs_left.pop();c=caps_left.pop();ar.append(a);cp.append(c);F+=a[0]+c[0]+2*R
        Fc+=F;share.append(dict(E=E,E2=E2,arcs=ar,caps=cp,F=F,e=(Lc-Fc)//2))
        assert (Lc-Fc)%2==0 and abs(Lc-Fc)<=R+tol,'parity/claim'
    u=[x for x in S[-1] if x!=z2][0];Em=take(u,order[m-1])
    assert all(not x for x in use.values())
    share.append(dict(E=Em,arcs=arcs_left,caps=caps_left))
    assert len(caps_left)==len(arcs_left)
    if verbose: print('  arcs per stretch',[len(x['arcs']) for x in share],'e/R',[round(x['e']/R,2) for x in share[:-1]],'R',R,'upper',U1,'s',s)
    # exchange rows
    cur0=0;gap=4*(2*(8*k+2))+12
    rows=[]
    for i in range(m-1):
        e=share[i]['e'];x=math.ceil(R/10)*(1 if e>=0 else -1)
        for diff in (e+x,-x):
            for tr in range(20000):
                r2=rng.randint(gap,R-10500);r=r2+diff
                if gap<=r<=R-10500 and all(abs(r-o[0])>=gap and abs(r2-o[0])>=gap for o in rows) and abs(r-r2)>=gap: break
            else: raise Exception('no room')
            rows.append((r,i,i+1));rows.append((r2,i+1,i))
    rows.sort()
    owner={};specroot=set()
    def root(p): return g.find(b.cur[p])
    for i,sh in enumerate(share):
        for a in sh['arcs']: owner[root(a[1])]=i
        for E in ([sh['E'],sh['E2']] if i<m-1 else [sh['E']]):
            owner[root(E[0])]=i;specroot.add(root(E[0]))
    base=len(g.edges);width=w
    row0=list(b.cur)
    nstage=[0]
    def rowsdone(): return (len(g.edges)-base)//w
    for r,i,j in rows:
        sr={g.find(n) for n in specroot}
        ow={g.find(a):v for a,v in owner.items()}
        arcs_i={}
        for p in range(w):
            rt=root(p)
            if ow.get(rt)==i and rt not in sr: arcs_i[rt]=p
        ch=rng.sample(sorted(arcs_i.values()),4)
        b.route(dict(zip(ch,[4,5,3,7])))
        b.pad(r-1-rowsdone())
        rs=[root(p) for p in (4,5,3,7)];assert len(set(rs))==4 and all(ow[x]==i for x in rs)
        up={0:(4,5),3:(3,7),4:(8,),5:(6,),6:(1,),7:(2,),8:(0,)}
        e1=[(a,q-4+h) for h,l in up.items() for a in l]+[(p,b.Pt[p]) for p in range(9,w)]
        down={1:(3,4),2:(5,7),4:(8,),5:(6,),6:(0,),7:(1,),8:(2,)}
        e2=[(q-4+h,w-9+y) for h,l in down.items() for y in l]+[(x,b.Pt[x]) for x in range(w) if not q-4<=x<=q+4]
        b.stage(e1,w);b.stage(e2,w)
        owner={g.find(a):v for a,v in ow.items()}
        owner[root(w-9+3)]=j;owner[root(w-9+5)]=i
        specroot={g.find(n) for n in sr}
    # last rearrangement to row R-1
    sr={g.find(n) for n in specroot};ow={g.find(a):v for a,v in owner.items()}
    pieces={}
    for p in range(w): pieces.setdefault(root(p),[]).append(p)
    # which special stretch end each special strand is
    LA={}
    for x,y in g.edges[base:]: LA.setdefault(x,[]).append(y);LA.setdefault(y,[]).append(x)
    origin={}
    for p in range(w):
        if root(p) in sr:
            prev=None;x=b.cur[p]
            while True:
                nx=[y for y in LA.get(x,[]) if y!=prev]
                if not nx: break
                assert len(nx)==1;prev,x=x,nx[0]
            origin[row0.index(x)]=p
    E_at={}
    for i,sh in enumerate(share):
        if i<m-1: E_at[i,S[i][0]]=origin[sh['E'][0]];E_at[i,S[i][1]]=origin[sh['E2'][0]]
        else: E_at[i,u]=origin[sh['E'][0]]
    assert len(set(E_at.values()))==2*m-1
    want={};swap=None
    for i,sh in enumerate(share):
        al=[ps for rt,ps in pieces.items() if rt not in sr and ow[rt]==i]
        assert len(al)==len(sh['arcs']),(i,len(al),len(sh['arcs']))
        cp=sh['caps'];pos=E_at[i,S[i][0] if i<m-1 else u]
        for n_,c in enumerate(cp):
            want[pos]=c[1]
            if n_<len(al):
                a=al[n_];want[a[0]]=c[2];pos=a[1];swap=(a[0],a[1])
            else:
                if i<m-1: want[E_at[i,S[i][1]]]=c[2]
                else: assert False
        if i==m-1:
            # equal numbers of arcs and caps: the last arc ends in the strand of z2
            want[pos]=zstr[1]
    assert len(want)==w
    want={a:b.Pm[t] for a,t in want.items()}
    even_perm_fix(want,swap[0],swap[1])
    b.route(dict(list(want.items())[:w-2]))
    b.pad(R-1-rowsdone())
    # glue: final plain stage to row R = second part's last row
    A,Ap=g.cnt[1-b.side],None
    sR=1-b.side;A=g.cnt[sR];A_o=g.cnt[1-sR]
    A2n,A2o=g2.cnt[b2.side],g2.cnt[1-b2.side]
    A2n-=0
    idmap={}
    for x in range(len(g2.side)):
        same=g2.side[x]==b2.side
        side=sR if same else 1-sR
        num=A+A2n-1-g2.idx[x] if same else A_o+A2o-1-g2.idx[x]
        g.side.append(side);g.idx.append(num);g.par.append(len(g.par));idmap[x]=len(g.par)-1
    for x,y in g2.edges: g.edge(idmap[x],idmap[y])
    for p in range(w): g.edge(b.cur[p],idmap[last[w-1-b.Pt[p]]])
    return g,N,case,used_rows,R,s
def check(g,T,N):
    n=N+1;assert len(g.side)==n and len(g.edges)==N,(len(g.side),n,len(g.edges),N)
    lab=[g.idx[x] if g.side[x]==0 else N-g.idx[x] for x in range(n)]
    assert sorted(lab)==list(range(n)),'numbers'
    assert sorted(abs(lab[a]-lab[c]) for a,c in g.edges)==list(range(1,N+1)),'lengths'
    mx=max(lab[x] for x in range(n) if g.side[x]==0);mn=min(lab[x] for x in range(n) if g.side[x]==1);assert mx<mn,'alpha'
    adj=[[] for _ in range(n)]
    for a,c in g.edges: adj[a].append(c);adj[c].append(a)
    # connected
    seen=bytearray(n);st=[0];seen[0]=1;cn=1
    while st:
        x=st.pop()
        for y in adj[x]:
            if not seen[y]: seen[y]=1;cn+=1;st.append(y)
    assert cn==n
    # wanted tree as explicit graph
    wa=[];
    def nd(): wa.append([]);return len(wa)-1
    def ed(a,c): wa[a].append(c);wa[c].append(a)
    ids={}
    for (u,v),l in zip(T['S'],T['lam']):
        for x in (u,v):
            if x not in ids: ids[x]=nd()
        prev=ids[u]
        for i in range(l-1): y=nd();ed(prev,y);prev=y
        ed(prev,ids[v])
    for v,c in T['lost'].items():
        for i in range(c): ed(ids[v],nd())
    assert len(wa)==n,(len(wa),n)
    assert canon(adj)==canon(wa),'not the tree'
CODES={}
def canon(adj):
    n=len(adj);deg=[len(a) for a in adj];layer=[x for x in range(n) if deg[x]<=1];removed=bytearray(n);left=n;kids=[[] for _ in range(n)]
    code=[0]*n
    while left>2:
        nxt=[];left-=len(layer)
        for x in layer:
            removed[x]=1;code[x]=CODES.setdefault(tuple(sorted(kids[x])),len(CODES))
            for y in adj[x]:
                if not removed[y]:
                    kids[y].append(code[x]);deg[y]-=1
                    if deg[y]==1: nxt.append(y)
        layer=nxt
    if len(layer)==1: return (CODES.setdefault(tuple(sorted(kids[layer[0]])),len(CODES)),)
    a,c=layer
    ca=CODES.setdefault(tuple(sorted(kids[a])),len(CODES));cc=CODES.setdefault(tuple(sorted(kids[c])),len(CODES))
    return tuple(sorted((ca,cc)))
def skel(g):
    adj=[[] for _ in g.side]
    for a,c in g.edges: adj[a].append(c);adj[c].append(a)
    out=[]
    big={x for x,a in enumerate(adj) if len(a)>=3 or (len(a)==1 and len(adj[a[0]])<3)}
    for x in big:
        for y in adj[x]:
            prev=x;n=1
            while len(adj[y])==2: prev,y=y,[t for t in adj[y] if t!=prev][0];n+=1
            if x<y or len(adj[y])==1 and y not in big: out.append((len(adj[x]),len(adj[y]),n))
    from collections import Counter
    return Counter(out)
