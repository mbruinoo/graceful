# Reader B's check of long_arms_short_B_29dec.md. usage: python3 check.py mode count seed
#   mode 1: Theorem 1'   2: Theorem 2' (every far place)   3: Theorem 3'   4: Theorem 4+ (spine trees, exempt junctions)
# BREAK=1 puts the far end of the skipping edge one place off in order II: the tester must then refuse.
import collections, os, random, re, subprocess, sys
here=os.path.dirname(os.path.abspath(__file__)); sys.setrecursionlimit(20000)
BREAK=os.environ.get('BREAK')=='1'
srv=subprocess.Popen([here+'/piece'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
C=collections.Counter()
# ---------------------------------------------------------------- words and blocks.  block = [colours, places, edges]
def shape(w):
    col=[];E=[];s=0;last=None;sp=[]
    for ch in w:
        v=len(col);col.append(s);sp.append(v)
        if last is not None:E.append((last,v))
        last=v
        if ch!='0':
            m=len(col);col.append(1-s);E.append((v,m))
            for _ in range(int(ch)-1):E.append((m,len(col)));col.append(s)
        s^=1
    return col,E,sp
def nn(w):return sum(int(c)+1 for c in w)
def cnt(w,c):return shape(w)[0].count(c)
def isopen(w):                                  # the inner letters (3 before, 3 after) are not all 1/3, not 0,2 in turn
    m=w[3:len(w)-3]
    if len(m)<1 or all(c in '13' for c in m):return False
    return not any(all(c==(b if i&1 else a) for i,c in enumerate(m)) for a,b in ('02','20'))
def good(w):return '000' not in w and nn(w)>=26 and isopen(w)
def rich(w):
    if '000' in w:return False
    return not any(all(c in '13' for c in w[i:i+8]) or w[i:i+8] in ('02020202','20202020') for i in range(len(w)-7))
def D(w,p,q):
    """piece with first spine node on place p, last on place q: must be a request Statement D covers"""
    col,E,sp=shape(w);A=col.count(0);x=col[sp[-1]];B=col.count(x)
    assert '000' not in w and nn(w)>=26 and isopen(w),('piece not good',w,nn(w))
    assert 0<=p<A and 0<=q<B and not(x==0 and p==q),('places',w,p,q,A,B)
    ok=lambda a,b:min(a,b)<=4 and (min(a,b)>0 or max(a,b)>=5)
    assert ok(p,q) or ok(A-1-p,B-1-q),('not a request of D',w,p,q,A,B)
    srv.stdin.write(f'{w} {p} {q}\n');srv.stdin.flush();r=srv.stdout.readline().split()
    if r==['FAIL']:raise RuntimeError(f'labeller gave up {w} {p} {q}')
    pl=list(map(int,r));assert pl[sp[0]]==p and pl[sp[-1]]==q;C['long pieces']+=1
    return [col,pl,E]
def anyend(w,p):
    """first spine node on place p, far end wherever Statement D allows"""
    col,E,sp=shape(w);A=col.count(0);B=col.count(col[sp[-1]])
    q=B-1 if p<=4 else (0 if p>=A-5 else 1)
    return D(w,p,q)
def size(b,c):return b[0].count(c)
def depth(b,v):return size(b,b[0][v])-1-b[1][v]
def inside_out(b):
    s=(size(b,0),size(b,1));return [b[0],[s[c]-1-p for c,p in zip(b[0],b[1])],b[2]]
def stack(blocks,edges):
    """blocks lowest first; edges (i,a,j,b). Colour names of blocks are swapped as the edges ask; places are raised."""
    nb=collections.defaultdict(list)
    for i,a,j,b in edges:nb[i].append((a,j,b));nb[j].append((b,i,a))
    flip={0:0};todo=[0]
    while todo:
        i=todo.pop()
        for a,j,b in nb[i]:
            if j not in flip:flip[j]=flip[i]^blocks[i][0][a]^blocks[j][0][b]^1;todo.append(j)
    assert len(flip)==len(blocks) and len(edges)==len(blocks)-1
    col=[];pl=[];E=[];off=[];s=[0,0]
    for i,bl in enumerate(blocks):
        o=len(col);off.append(o);cc=[c^flip[i] for c in bl[0]]
        col+=cc;pl+=[p+s[c] for c,p in zip(cc,bl[1])];E+=[(a+o,b+o) for a,b in bl[2]]
        s[0]+=cc.count(0);s[1]+=cc.count(1)
    E+=[(off[i]+a,off[j]+b) for i,a,j,b in edges]
    return [col,pl,E],off
def test(b):
    col,pl,E=b;n=len(col);assert len(E)==n-1,'edges'
    lab=[p if c==0 else n-1-p for c,p in zip(col,pl)]
    assert sorted(lab)==list(range(n)),'labels'
    assert sorted(abs(lab[a]-lab[c]) for a,c in E)==list(range(1,n)),'lengths'
    low=max(lab[v] for v in range(n) if col[v]==0)
    assert all(min(lab[a],lab[c])<=low<max(lab[a],lab[c]) for a,c in E),'alpha'
    par=list(range(n))
    def f(i):
        while par[i]!=i:par[i]=par[par[i]];i=par[i]
        return i
    for a,c in E:
        assert f(a)!=f(c),'cycle';par[f(a)]=f(c)
    C['whole trees']+=1
# ---------------------------------------------------------------- the small pieces and the two tables of starts
def table(f):
    T={}
    for l in open(here+'/'+f):
        r=l.split();w,c,d=r[0],int(r[1]),int(r[2]);pl=list(map(int,r[3:]))
        col,E,sp=shape('0'+w);b=[col,pl,E];x=sp[-1]
        assert '000' not in w and len(pl)==len(col)
        for k in (0,1):assert sorted(p for cc,p in zip(col,pl) if cc==k)==list(range(col.count(k)))
        assert sorted(pl[a]+pl[e] for a,e in E)==list(range(len(col)-1))
        assert pl[0]==c and depth(b,x)==d
        T[w]=(c,d,b,x)
    return T
def covers(T,L):
    n=0
    def go(s,found):
        nonlocal n
        found=found or s in T
        if len(s)==L:n+=1;assert found,('no start',s);return
        for ch in '0123':
            if not (s+ch).endswith('000'):go(s+ch,found)
    go('',False);return n
TA=table('table_A.txt');TB=table('table_B.txt')
assert all(c==4 and d<=3 and len(w)<=8 for w,(c,d,b,x) in TA.items())
assert all(c in (1,4) and c>=1+(w[0]!='0') and d<=5 and len(w)<=6 for w,(c,d,b,x) in TB.items())
def start(T,w):return next(w[:m] for m in range(1,9) if w[:m] in T)
ONE={}                              # U = u + some letters: (d = place of u, p = depth of u, block, x)
def small(w):
    if w not in ONE:
        if len(w)==1:pl={'0':[0,0],'1':[0,0,1],'2':[1,1,0,0],'3':[1,2,0,0,1]}[w]
        else:
            txt=open(here+'/../long_arms_4_B_29dec.md').read().split('## 5. The small table')[1]
            pl=list(map(int,re.findall(r'\d+',re.search(r'^\| '+w+r' \|(.*)\|$',txt,re.M).group(1).split('|')[3])))
        col,E,sp=shape('0'+w);b=[col,pl,E]
        assert len(pl)==len(col) and sorted(pl[a]+pl[e] for a,e in E)==list(range(len(col)-1))
        for k in (0,1):assert sorted(p for cc,p in zip(col,pl) if cc==k)==list(range(col.count(k)))
        ONE[w]=(pl[0],depth(b,0),b,sp[-1])
    return ONE[w]
# ---------------------------------------------------------------- one meeting node: G below, arms X and Y
def meet(T,X,Y,Gat,restat,Yat=None):
    """u joins the root of G, the arm X and the arm Y (words, or Yat/restat for branching ones).
    Gat(d): (block, root) with root on DEPTH d.  restat(P, place): (block, root) for X without its start, root on place.
    Returns block, offsets of G."""
    Xw,Xo=X;Yw,Yr=Y
    P=start(T,Xw);c,d,U,x=T[P]
    if Xo<=Yr+c-1:
        g,gr=Gat(c);xr,b=restat(P,d)
        t=Xo-c;
        if BREAK: t=t-1 if t>0 else t+1
        y=Yat(t) if Yat else anyend(Yw,t)
        C['order II']+=1;C['start letters %d'%len(P)]+=1
        return stack([g,U,xr,y],[(0,gr,1,0),(1,x,2,b),(1,0,3,0)])
    d,p,U,x=small(Xw[0])
    g,gr=Gat(d);y=Yat(p) if Yat else anyend(Yw,p);a=anyend(Xw[1:],Yr)
    C['order I']+=1
    return stack([g,U,y,a],[(0,gr,1,0),(1,0,2,0),(1,x,3,0)])
# ---------------------------------------------------------------- random words
def word(n,style,pred):
    """random word with >= n nodes and < n+4 satisfying pred; letters added one at a time"""
    while True:
        w='';k=0;stuck=0
        while nn(w)<n and stuck<60:
            if style=='any':c=random.choice('0123')
            elif style=='fat':c=random.choice('33333331' ) if random.random()<.93 else random.choice('02')
            elif style=='thin':c=random.choice('0001') if random.random()<.95 else random.choice('23')
            else:c=('0' if k%2 else '2') if random.random()<.9 else random.choice('0123')
            z=w+c
            if '000' in z or (pred is rich and len(z)>=8 and not rich(z[-8:])):
                stuck+=1
                if style=='fat':z=w+random.choice('20')
                elif style=='alt':z=w+random.choice('13')
                else:continue
                if '000' in z or (pred is rich and not rich(z[-8:])):continue
            w=z;k+=1;stuck=0
        if random.random()<.25 and nn(w)>=n:w='00'+random.choice('123')+w[3:]
        if nn(w)>=n and pred(w):return w
STY=['any','fat','thin','alt']
def stretch(lo,hi,tail=0):
    """a good stretch, still good after its first `tail` letters; often near the smallest size"""
    while True:
        n=lo if random.random()<.5 else random.randint(lo,hi)
        sty=random.choice(STY+['edge'])
        if sty=='edge':                      # only one inner letter outside 1,3
            w=word(n,'any',lambda z:'000' not in z)
            w=''.join(random.choice('13') for _ in w);i=random.randrange(len(w));w=w[:i]+random.choice('02')+w[i+1:]
        else:w=word(n,sty,lambda z:'000' not in z)
        if good(w) and (not tail or good(w[tail:])):return w
def arm_with_tail(k,hi):
    while True:
        head=''.join(random.choice('0012') for _ in range(k)) if random.random()<.5 else word(k,'any',lambda z:'000' not in z)[:k]
        w=head+stretch(26,hi)
        if len(head)==k and '000' not in w and good(w[k:]):return w
# ---------------------------------------------------------------- Theorem 3'
def rn(T):
    if isinstance(T,str):return cnt(T,0),cnt(T,1)
    R,X,Y=T;x=rn(X);y=rn(Y)
    c=[1+x[1]+y[1]+cnt(R,1),x[0]+y[0]+cnt(R,0)];k=len(R)%2
    return c[k],c[1-k]
def top(T):return T if isinstance(T,str) else T[0][::-1]
def K(T):return 10**9 if isinstance(T,str) else cnt(T[0][::-1],0)-6
def cond(R,X,Y):
    t=rn(X)[1]-4;d=rn(Y)[0]-1-t
    return good(R) and good(top(X)[8:]) and '000' not in top(X) and t>=0 and d>=0 and (t<=K(Y) or d<=K(Y))
def lab(T,q):
    """(block, root) of the class-M tree T with the root on place q"""
    if isinstance(T,str):return anyend(T,q),0
    R,X,Y=T;assert cond(R,X,Y) and 0<=q<=K(T),('cond',q,K(T))
    col,E,sp=shape(R);far=sp[-1];A=col.count(0)
    def G(d):return D(R,A-1-d,q),0
    def rest(P,place):
        xr=top(X)[len(P):]
        if isinstance(X,str):return anyend(xr,place),0
        return lab((xr[::-1],X[1],X[2]),place)
    def Yat(t):
        if isinstance(Y,str):return anyend(Y,t)
        col2,E2,sp2=shape(Y[0])
        if t<=K(Y):b,r=lab(Y,t);C['Y by place']+=1
        else:b,r=lab(Y,rn(Y)[0]-1-t);b=inside_out(b);C['Y by depth']+=1
        return b,r
    def Yb(t):                                  # Y's block is joined at node 0, so bring its root there
        if isinstance(Y,str):return anyend(Y,t)
        return reroot(*Yat(t))
    b,off=meet(TA,(top(X),rn(X)[1]),(None,rn(Y)[0]),G,rest,Yb)
    return b,off[0]+far
def reroot(b,r):
    """renumber so that node r is node 0"""
    perm=list(range(len(b[0])));perm[0],perm[r]=perm[r],perm[0]
    return [[b[0][perm[i]] for i in range(len(perm))],[b[1][perm[i]] for i in range(len(perm))],[(perm[a],perm[c]) for a,c in b[2]]]
def build3(h):
    if h==0:return stretch(26,random.choice([30,80,400]))
    for _ in range(200):
        A=build3(random.randint(0,h-1));B=build3(random.randint(0,h-1));R=stretch(26,random.choice([30,60,300]))
        if isinstance(A,str):A=arm_with_tail(random.randint(1,8),random.choice([30,90,300]))
        for X,Y in ((A,B),(B,A)):
            if cond(R,X,Y):return (R,X,Y)
    return stretch(30,300)
# ---------------------------------------------------------------- spine trees with exempt junctions (Theorem 4+)
def make():
    J=random.choice([1,1,2,3,3,4,6,9,12])
    adj=collections.defaultdict(list)
    for u in range(1,J):
        v=u-1 if random.random()<.4 and len(adj[u-1])<3 else random.choice([v for v in range(u) if len(adj[v])<3])
        adj[u].append(v);adj[v].append(u)
    nxt=J
    for u in range(J):
        while len(adj[u])<3:adj[u].append(nxt);adj[nxt].append(u);nxt+=1
    ends=lambda u:[v for v in adj[u] if v>=J]
    E={u for u in range(J) if len(ends(u))>=2 and random.random()<.85}
    if not E:return None
    arms={u:random.sample(ends(u),2) for u in E}
    def branch(w,b):
        st=[frozenset((w,b))];nodes=[];todo=[(b,w)]
        while todo:
            x,par=todo.pop();nodes.append(x)
            for y in adj[x]:
                if y!=par:st.append(frozenset((x,y)));todo.append((y,x))
        return st,sum(x<J for x in nodes)
    sB={};s={}
    for w in range(J):
        if w in E:continue
        b=random.choice(adj[w]);rest=[v for v in adj[w] if v!=b]
        sB[w]=b;s[w]=frozenset((w,random.choice(rest)))
    edges={frozenset((x,y)) for x in adj for y in adj[x]}
    armset={frozenset((u,v)) for u in E for v in arms[u]}
    n={e:(random.choice([75,75,76,78,84]) if e in armset and random.random()<.85 else random.choice([75,75,80,110,400])) for e in edges}
    words={}
    def put(e):
        a,b=sorted(e);w=word(n[e],random.choice(['fat','fat','any','alt','thin']),rich)
        words[(a,b)]=w;words[(b,a)]=w[::-1];n[e]=nn(w)          # n[e] is the true number of nodes
    for e in edges:put(e)
    for _ in range(40):
        changed=False
        for e in edges:
            need=0
            for w in s:
                if s[w]==e:
                    st,j=branch(w,sB[w]);need+=sum(n[f] for f in st)+j+22
            for u in E:
                if u in e and e not in armset:
                    other=next(iter(e-{u}))
                    if s.get(other)==e:
                        st,j=branch(other,sB[other]);need=max(need,sum(n[f] for f in st)+j+100)
            if n[e]<need:
                n[e]=need+random.choice([0,0,1,7])
                if n[e]>12000:return None
                put(e);changed=True
        if not changed:break
    else:return None
    if sum(n.values())>25000:return None
    banned=set()
    for w in s:banned|=set(branch(w,sB[w])[0])
    roots=[r for r in range(J,nxt) if frozenset((r,adj[r][0])) not in banned|armset]
    if not roots:
        assert len(E)>1,'one exempt junction and no root';return None
    return J,adj,E,arms,sB,s,words,random.choice(roots),branch
def intended(J,adj,words):
    g=collections.defaultdict(list);k=[J+0]
    def new():
        k[0]+=1;return ('v',k[0])
    def edge(a,b):g[a].append(b);g[b].append(a)
    for a in adj:
        for b in adj[a]:
            if a<b:
                col,E,sp=shape(words[(a,b)]);ids=[new() for _ in col]
                for x,y in E:edge(ids[x],ids[y])
                for end,v in ((a,ids[sp[0]]),(b,ids[sp[-1]])):
                    if end<J:edge(('j',end),v)
    ix={v:i for i,v in enumerate(g)}
    return [(ix[a],ix[b]) for a in g for b in g[a] if ix[a]<ix[b]]
CODES={}
def canon(E):
    n=len(E)+1;g=[[] for _ in range(n)]
    for a,b in E:g[a].append(b);g[b].append(a)
    deg=[len(x) for x in g];layer=[v for v in range(n) if deg[v]<=1];left=n
    while left>2:
        left-=len(layer);new=[]
        for v in layer:
            for u in g[v]:
                deg[u]-=1
                if deg[u]==1:new.append(u)
        layer=new
    out=[]
    for r in layer:
        par={r:None};order=[r]
        for v in order:
            for u in g[v]:
                if u!=par[v]:par[u]=v;order.append(u)
        code={}
        for v in reversed(order):
            key=tuple(sorted(code[u] for u in g[v] if u!=par[v]))
            code[v]=CODES.setdefault(key,len(CODES))
        out.append(code[r])
    return sorted(out)
def solve4(inst):
    """the induction of long_arms_4_B_29dec.md section 4.3, with the new step at exempt junctions"""
    J,adj,E,arms,sB,s,words,root,branch=inst
    par={root:None};order=[root]
    for v in order:
        for u in adj[v]:
            if u!=par[v]:par[u]=v;order.append(u)
    low={};upper={}                                   # per junction v: its parent stretch read from the parent
    for v in range(J):
        p=par[v];e=frozenset((p,v));w=words[(p,v)]
        if p<J and s.get(p)==e and (s.get(v)==e or v in E):
            st,j=branch(p,sB[p]);need=sum(nn(words[tuple(sorted(f))]) for f in st)+j+22
            k=next(k for k in range(1,len(w)) if nn(w[:k])>=need)
            upper[v]=w[:k];low[v]=w[k:];C['cut stretches']+=1
            assert nn(low[v])>=75 and rich(low[v]) and rich(upper[v])
        else:low[v]=w
    R=lambda u:low[u][::-1]                           # parent stretch (or lower piece) read from u upwards
    def farend(w):return shape(w)[2][-1]
    def P(u,e):
        """(block, node): R and all below u, upper end of R at depth e"""
        Rw=R(u);col,_,sp=shape(Rw);A=col.count(0);far=sp[-1];B=col.count(col[far])
        def Rpiece(c):return D(Rw,A-1-c,e)            # end next to u at depth c, upper end on place e
        if u in E:
            X,Y=arms[u]
            if random.random()<.5:X,Y=Y,X
            Xw,Yw=words[(u,X)],words[(u,Y)];Xo,Yr=cnt(Xw,1),cnt(Yw,0)
            def rest(Pw,d):
                assert len(Xw)>=20 and len(Xw[len(Pw):])>=14 and rich(Xw[len(Pw):])
                return anyend(Xw[len(Pw):],d),0
            b,off=meet(TB,(Xw,Xo),(Yw,Yr),lambda c:(Rpiece(c),0),rest)
            C['exempt junctions']+=1
            if nn(Xw)<85 and Xo<=Yr+1:C['exempt: order II with X under 85 nodes']+=1
            return inside_out(b),off[0]+far
        b,d,un,(kind,enode)=body(u)
        if kind=='b':
            st,off=stack([Rpiece(d)]+b[0],[(0,0,1,un)]+[(i+1,a,j+1,c) for i,a,j,c in b[1]])
            return inside_out(st),off[0]+far
        return b,enode
    def child(u,v,e):
        """(block, node next to u) for a child branch that was not chosen, that node at depth e"""
        w=words[(u,v)]
        if v>=J:
            col,_,sp=shape(w);A=col.count(0);B=col.count(col[sp[-1]])
            return D(w,A-1-e,B-1-5),0
        assert v not in upper
        return P(v,e)
    def body(u):
        """W junction: returns (blocks-and-edges or finished block, d, node u, ...)"""
        nb=[v for v in adj[u] if v!=par[u]]
        sv=next(iter(s[u]-{u}));bv=sB[u]
        casea = sv==par[u]
        assert casea or (sv in nb and bv in nb and sv!=bv)
        assert bv!=par[u]
        if casea:S=R(u)
        else:S=upper.get(sv,words[(u,sv)]) if sv<J else words[(u,sv)]
        # B with its root on depth p; p is fixed by U
        col,_,_=shape(S);s0,s1=col.count(1),col.count(0)
        # colour counts of the branch, from the intended words
        beta1,beta0=colours(u,bv)
        m=1 if s0>=beta1+7 else 2
        d,p,U,x=small(S[:m]);C['m=%d'%m]+=1
        beta=beta1 if m==1 else beta0
        A=S[m:];acol,_,asp=shape(A);na=acol.count(0);nf=acol.count(acol[asp[-1]])
        Bb,br=child(u,bv,p);assert size(Bb,Bb[0][br])==beta1;Bb=inside_out(Bb)
        delta=depth(U,x)
        def Apiece(dA):return D(A,delta+beta,nf-1-dA)
        if casea:
            C['case a']+=1
            T=next(v for v in nb if v!=bv);Tb,tr=child(u,T,d)
            e_=CUR[u]
            st_,off=stack([Tb,U,Bb,Apiece(e_)],[(0,tr,1,0),(1,0,2,br),(1,x,3,0)])
            return st_,d,None,('a',off[3]+asp[-1])
        C['case b']+=1
        blocks=[U,Bb];edges=[(0,0,1,br),(0,x,2,0)]
        if sv>=J:
            blocks.append(Apiece(1));C['Y none']+=1
        elif sv in upper:
            CUR[sv]=1;Yb,yn=P(sv,1);Yb=inside_out(Yb)
            blocks+= [Apiece(1),Yb];edges.append((2,asp[-1],3,yn));C['Y lower piece']+=1
        else:
            assert sv not in E
            Yb,dv,vn=Q(sv);blocks+=[Apiece(dv),Yb];edges.append((2,asp[-1],3,vn));C['Y junction']+=1
        return (blocks,edges),d,0,('b',None)
    def Q(v):
        b,d,un,(kind,_)=body(v);assert kind=='b'
        st,off=stack(b[0],b[1]);return st,d,off[0]+un
    CUR={}
    def colours(u,v):
        """(nodes of the branch at u towards v on the colour of its node next to u, others)"""
        def stretch_from(a,b,flip):
            w=words[(a,b)];col,_,sp=shape(w);c=[col.count(flip),col.count(1-flip)]
            if b<J:
                jc=flip^col[sp[-1]]^1;c[jc]+=1
                for y in adj[b]:
                    if y!=a:
                        cc=stretch_from(b,y,jc^1);c[0]+=cc[0];c[1]+=cc[1]
            return c
        # flip = the colour of the first spine node
        return tuple(stretch_from(u,v,0))
    Pold=P                                            # case (a) of body() needs the depth e asked of P
    def P2(u,e):
        CUR[u]=e;return Pold(u,e)
    P=P2
    u0=adj[root][0];e=random.randrange(5)
    b,rootnode=P(u0,e)
    assert depth(b,rootnode)==e
    return b
def run4():
    while True:
        inst=make()
        if inst is None:continue
        J,adj,E,arms,sB,s,words,root,branch=inst
        b=solve4(inst);test(b)
        assert canon(b[2])==canon(intended(J,adj,words)),'not the intended tree'
        for u in E:
            for v in arms[u]:
                a=nn(words[(u,v)]);C['smallest exempt arm']=min(C.get('smallest exempt arm') or a,a)
                if words[(u,v)].startswith('00'):C['exempt arm begins 00']+=1
        C['junctions max']=max(C['junctions max'],J);return len(b[0])
if __name__=='__main__':
    mode,count,seed=map(int,sys.argv[1:4]);random.seed(seed);done=0;lo=10**9;hi=0;refused=0;tried=0
    while done<count:
        used=C['order II']
        try:
            if mode==1:
                G0=stretch(26,random.choice([30,200]));X=arm_with_tail(6,random.choice([30,90,600]))
                Y=stretch(26,random.choice([30,200,900]))
                assert good(X[6:])
                def rest(P,d):return anyend(X[len(P):],d),0
                b,_=meet(TB,(X,cnt(X,1)),(Y,cnt(Y,0)),lambda d:(anyend(G0,cnt(G0,0)-1-d),0),rest)
                test(b);assert len(b[0])==1+nn(G0)+nn(X)+nn(Y);n=len(b[0])
                C['smallest X']=min(C.get('smallest X') or nn(X),nn(X))
            elif mode==2:
                R=stretch(26,random.choice([30,70]));X=arm_with_tail(random.randint(1,8),random.choice([30,90,300]))
                Y=stretch(26,random.choice([30,120]));T=(R,X,Y)
                if not cond(*T) or cnt(X,1)>cnt(Y,0)+3:continue
                for q in range(K(T)+1):
                    b,r=lab(T,q);test(b);assert b[1][r]==q and len(b[0])==sum(rn(T));done+=1;n=len(b[0])
                done-=1
            elif mode==3:
                T=build3(random.randint(1,4))
                if isinstance(T,str):continue
                q=random.choice([0,K(T),random.randint(0,K(T))]);b,r=lab(T,q);test(b)
                assert b[1][r]==q and len(b[0])==sum(rn(T)) and size(b,b[0][r])==rn(T)[0];n=len(b[0])
            else:
                before=C['order II'];n=run4()
            done+=1;lo=min(lo,n);hi=max(hi,n)
            if BREAK and C['order II']>used:raise SystemExit('BROKEN RULE ACCEPTED')
        except AssertionError as ex:
            if not BREAK:raise
            refused+=1;done+=1
    if BREAK:print(f'mode {mode} seed {seed} BROKEN RULE: {refused} of {done} refused');sys.exit(0 if refused else 1)
    print(f'mode {mode} seed {seed}: {done} labellings right, {lo}..{hi} nodes; {dict(sorted(C.items()))}')
