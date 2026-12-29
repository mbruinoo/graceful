# Builder and tester for LONG_ARMS_4_ENDS.md (end junctions with no chosen stretch). From referee A's build.py.
# usage: python3 ends.py seed trees [maxnodes] [comb]      Every whole tree is tested from the definition.
import random, subprocess, sys, os, collections
here=os.path.dirname(os.path.abspath(__file__))+'/../../../../src/lobster/longarms4ends'
sys.setrecursionlimit(10000)
SHORT={l.split()[0]:list(map(int,l.split()[3:])) for l in open(here+'/../longarms_short/starts.txt') if l[0]!='#'}
srv=subprocess.Popen([os.environ['PIECE4']],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
TABLE={}
for l in open(here+'/../longarms/utable.txt'):
    r=l.split(); TABLE[r[0]]=(int(r[1]),int(r[2]),int(r[3]),list(map(int,r[4:])))
def shape(w):
    col=[];E=[];sp=[];s=0;last=None
    for ch in w:
        v=len(col);col.append(s)
        if last is not None:E.append((last,v))
        last=v;sp.append(v);l=int(ch)
        if l:
            m=len(col);col.append(1-s);E.append((v,m))
            for k in range(1,l):E.append((m,len(col)));col.append(s)
        s^=1
    return col,E,sp
def nn(w):return sum(int(c)+1 for c in w)
def rich(w):
    if '000' in w:return False
    for i in range(len(w)-7):
        x=w[i:i+8]
        if all(c in '13' for c in x) or x in('02020202','20202020'):return False
    return True
def mixed(w):
    m=w[5:len(w)-5]
    if len(m)<2 or all(c in '13' for c in m):return False
    for a,b in('02','20'):
        if all(c==(b if i&1 else a) for i,c in enumerate(m)):return False
    return True
STAT=collections.Counter()
def request(w,p,q,needrich=True):
    """p, q places of first and last spine node; asserts it is a request Statement D covers as the page says"""
    col,E,sp=shape(w);A=col.count(0);x=col[sp[-1]];B=col.count(x)
    assert nn(w)>=26 and '000' not in w and (rich(w) or not needrich) and mixed(w) and mixed(w[::-1]),('piece not mixed/long',w,nn(w))
    assert 0<=p<A and 0<=q<B and not(x==0 and p==q),('places do not exist',w,p,q,A,B)
    ok=lambda a,b:min(a,b)<=4 and(min(a,b)>0 or max(a,b)>=5)
    assert ok(p,q) or ok(A-1-p,B-1-q),('not a request of D',w,p,q,A,B)
    srv.stdin.write(f'{w} {p} {q}\n');srv.stdin.flush();r=srv.stdout.readline().split()
    if r==['FAIL']:raise RuntimeError(f'labeller gave up {w} {p} {q}')
    pl=list(map(int,r));assert pl[sp[0]]==p and pl[sp[-1]]==q
    STAT['pieces']+=1;STAT['minpiece']=min(STAT.get('minpiece',10**9),nn(w))
    return col,E,sp,pl
def size(b,c):return b[0].count(c)
def depth(b,v):return size(b,b[0][v])-1-b[1][v]
def comp(b):
    s=(size(b,0),size(b,1));return [b[0],[s[c]-1-p for c,p in zip(b[0],b[1])],b[2]]
def flipc(b):return [[1-c for c in b[0]],b[1],b[2]]
def stack(blocks):
    col=[];pl=[];E=[];off=[];s=[0,0]
    for b in blocks:
        o=len(col);off.append(o);col+=b[0];pl+=[p+s[c] for c,p in zip(b[0],b[1])];E+=[(a+o,c+o) for a,c in b[2]]
        s[0]+=size(b,0);s[1]+=size(b,1)
    return [col,pl,E],off
def check(b):
    col,pl,E=b;n=len(col);assert len(E)==n-1
    for c in(0,1):assert sorted(p for k,p in zip(col,pl) if k==c)==list(range(col.count(c))),'places'
    assert all(col[a]!=col[c] for a,c in E),'colours'
    assert sorted(pl[a]+pl[c] for a,c in E)==list(range(n-1)),'sums'
# ---------- the intended tree
class Sk:            # junctions 0..J-1, ends J..; adj[x] = list of neighbours
    def __init__(s,J):
        s.J=J;adj=collections.defaultdict(list)
        for u in range(1,J):
            v=random.choice([v for v in range(u) if len(adj[v])<3]) if random.random()<.6 or len(adj[u-1])>=3 else u-1
            adj[u].append(v);adj[v].append(u)
        nxt=J
        for u in range(J):
            while len(adj[u])<3:adj[u].append(nxt);adj[nxt].append(u);nxt+=1
        s.adj=adj
    def side(s,u,v):
        """nodes of the skeleton beyond u in direction v, and the stretches of that branch"""
        st=[frozenset((u,v))];todo=[(v,u)];nodes=[]
        while todo:
            x,par=todo.pop();nodes.append(x)
            for y in s.adj[x]:
                if y!=par:st.append(frozenset((x,y)));todo.append((y,x))
        return nodes,st
def word(target,style):
    """a rich word with exactly target nodes"""
    for attempt in range(200):
        w='';left=target
        while left>0:
            st=style if style<5 else random.randrange(5)
            if st==0:c=random.choice('0123')
            elif st==1:c=random.choice('13') if random.random()<.86 else random.choice('02')
            elif st==2:c='3' if random.random()<.85 else random.choice('012')
            elif st==3:c=('0' if len(w)%2 else '2') if random.random()<.86 else random.choice('13')
            else:c='0' if random.random()<.55 else random.choice('0112')
            c=str(min(int(c),left-1))
            if not rich(w+c):
                c=random.choice([d for d in '0123' if int(d)<left and rich(w+d)] or ['x'])
                if c=='x':break
            w+=c;left-=int(c)+1
        if left==0:
            if random.random()<.35:
                z=list(w);
                for i in (0,1):
                    if random.random()<.8:z[i]='0'
                z=''.join(z)
                if nn(z)<=target and rich(z):
                    # put the nodes removed back somewhere in the far half
                    d=target-nn(z);z=list(z)
                    for i in range(len(z)-1,len(z)//2,-1):
                        a=min(d,3-int(z[i]));
                        if a and rich(''.join(z[:i])+str(int(z[i])+a)+''.join(z[i+1:])):z[i]=str(int(z[i])+a);d-=a
                    if d==0:w=''.join(z)
            if random.random()<.5:w=w[::-1]
            return w
    raise RuntimeError('no word')
def comb(sk,J):
    """path of junctions, one arm each (two at the ends)"""
    adj=collections.defaultdict(list)
    for u in range(J-1):adj[u].append(u+1);adj[u+1].append(u)
    nxt=J
    for u in range(J):
        while len(adj[u])<3:adj[u].append(nxt);adj[nxt].append(u);nxt+=1
    sk.adj=adj
def make(J,cap,style):
    """random skeleton, random choices s(u), B(u), lengths near the lower limits; None if impossible or too big"""
    sk=Sk(J);chosen={};Bd={};mode=random.random()
    for u in range(J):
        a,b=random.sample(sk.adj[u],2);chosen[u]=a;Bd[u]=b
        if mode<.3:  # prefer shared stretches
            for v in sk.adj[u]:
                if v<u and chosen.get(v)==u and Bd[u]!=v:chosen[u]=v
    if COMB:
        comb(sk,J)
        for u in range(J):
            free=[v for v in sk.adj[u] if v>=J];a=random.choice(free)
            b=random.choice([v for v in sk.adj[u] if v!=a]);chosen[u]=b;Bd[u]=a
    stretches={frozenset((u,v)) for u in range(J) for v in sk.adj[u]}
    ends=[u for u in range(J) if sum(v>=J for v in sk.adj[u])>=2]
    if not ends:return None
    E=set(random.sample(ends,random.choice([1,1,1,min(2,len(ends)),len(ends),random.randint(1,len(ends))])))
    arms={};fixed={}
    for u in E:
        x,y=random.sample([v for v in sk.adj[u] if v>=J],2);arms[u]=(x,y);del chosen[u];del Bd[u]
        lx=ARM+random.choice([0,0,0,1,2,3,30,300]);fixed[frozenset((u,x))]=lx
        fixed[frozenset((u,y))]=random.choice([75,76,lx,lx+random.randint(-5,5),lx+random.randint(-20,20),2*lx])
    users=collections.defaultdict(list)
    for u in chosen:users[frozenset((u,chosen[u]))].append(u)
    length={};state={}
    def L(s):
        if s in length:return length[s]
        if s in fixed:length[s]=fixed[s];return fixed[s]
        if s in state:raise KeyError   # circular: no lengths exist
        state[s]=1
        need=0
        # a stretch from an exempt junction that its other end chooses needs B + 100
        extra=78 if users.get(s) and any(v in E for v in s) else 0
        for u in users.get(s,[]):
            nodes,st=sk.side(u,Bd[u])
            need+=sum(L(t) for t in st)+sum(1 for x in nodes if x<J)+22
        base=75+(random.choice([0,0,0,1,2,3,30,200]) if not users.get(s) else random.choice([0,0,0,1,2,3,4,40]))
        n=max(need+extra+random.choice([0,0,0,0,1,2,3,7,50]),75) if users.get(s) else base
        length[s]=n;return n
    try:
        for s in sorted(stretches,key=lambda s:sorted(s)):L(s)
    except KeyError:return None
    if sum(length.values())+J>cap:return None
    W={}   # word read from min(s) to max(s)
    for s in stretches:W[s]=word(length[s],style if style>=0 else random.randrange(6))
    for u,(x,y) in arms.items():
        k=frozenset((u,x))
        if random.random()<.5:
            for _ in range(50):
                z='00'+word(length[k]-2,random.randrange(6))
                if rich(z):W[k]=z;break
        if W[k].startswith('00'):STAT['X_begins_00']+=1
    return sk,chosen,Bd,W,length,arms
def build(sk,chosen,Bd,W,arms,e):
    J=sk.J
    def rd(x,y):   # word of stretch x-y read from x
        w=W[frozenset((x,y))];return w if x<y else w[::-1]
    Bsize={}
    for u in chosen:
        nodes,st=sk.side(u,Bd[u]);Bsize[u]=sum(nn(W[t]) for t in st)+sum(1 for x in nodes if x<J)
    tot=collections.defaultdict(int)
    for u in chosen:tot[frozenset((u,chosen[u]))]+=Bsize[u]+22
    for s,t in tot.items():assert nn(W[s])>=t,'condition of Theorem 4'
    good=[f for f in sk.adj if f>=J and all(f not in sk.side(u,Bd[u])[0] for u in chosen) and all(f not in a for a in arms.values())]
    if not good:
        assert len(arms)>=2,'ROOT LEMMA FAILS with one exempt junction'
        STAT['no_root_(hypothesis_fails)']+=1;return None
    f=random.choice(good);u0=sk.adj[f][0]
    par={u0:f};order=[u0]
    for x in order:
        for y in sk.adj[x]:
            if y!=par[x] and y<J:par[y]=x;order.append(y)
    for u in chosen:assert Bd[u]!=par[u],'B(u) is the parent direction'
    shared={s for s in tot if min(s)<J and max(s)<J and chosen.get(min(s))==max(s) and chosen.get(max(s))==min(s)}
    # stretches R_u of an exempt u chosen by the junction w at the other end: cut as well
    forced={}
    for u in arms:
        w=par[u]
        if w<J and chosen.get(w)==u:forced[frozenset((u,w))]=(w,u)
    cuts={}   # stretch -> (upper word from upper junction, lower word from upper side)
    for s in shared:
        a,b=sorted(s);up,lo=(a,b) if par[b]==a else (b,a)
        w=rd(up,lo);opts=[k for k in range(1,len(w)) if nn(w[:k])>=Bsize[up]+22 and nn(w[k:])>=Bsize[lo]+19]
        assert opts,'no cut'
        k=opts[0] if random.random()<.45 else opts[-1] if random.random()<.8 else random.choice(opts)
        cuts[s]=(w[:k],w[k:]);STAT['cuts']+=1
    for s,(up,lo) in forced.items():
        w=rd(up,lo);assert nn(w)>=Bsize[up]+100,'R_u too short'
        opts=[k for k in range(1,len(w)) if nn(w[:k])>=Bsize[up]+22 and nn(w[k:])>=75]
        k=opts[0] if random.random()<.45 else opts[-1]
        cuts[s]=(w[:k],w[k:]);STAT['forced_cuts']+=1
    shared|=set(forced)
    # ---- a labelled block of branch hanging from x in direction v: node next to x (colour 0) on depth d
    def free(w,d):    # w read from the node next to the junction
        col,E,sp=shape(w);A=col.count(0);x=col[sp[-1]];B=col.count(x)
        near=A-1-d
        qs=[B-1-random.randrange(0,5) if random.random()<.3 else None]
        qs=[B-6,B-2,B-3,B-4,B-7,2,1,3,5,6];random.shuffle(qs)
        for q in qs:
            if not(x==0 and q==near) and min(d,B-1-q)<=4 and (min(d,B-1-q)>0 or max(d,B-1-q)>=5):
                col,E,sp,pl=request(w,near,q);return [col,pl,E],sp[0]
        raise RuntimeError('no far end')
    def branch(x,v,d):
        if v>=J:return free(rd(x,v),d)
        return claim(v,rd(v,x),d)
    def Upart(S):
        col,E,sp=shape('0'+S);A=col.count(0)
        return col,E,sp
    def common(u,S,Bv):
        """blocks U, B and the choice of m; S read from u. returns (U, iu, ix, B, ib, m, d, delta+beta)"""
        col,E,sp=shape(S);sig0=col.count(1)   # global colour 0 = the colour 1 of S's own shape
        probe,ib=branch(u,Bv,0) if False else (None,None)
        # nodes of B on each colour (b has colour 1) come from the tree itself
        nodes,st=sk.side(u,Bv);cnt=colcount(u,Bv)
        m=1 if sig0>=cnt[1]+7 else 2
        d,p,dl,places=TABLE[S[:m]]
        ucol,uE,usp=shape('0'+S[:m]);U=[ucol,places,uE];check(U);assert U[1][0]==d and depth(U,0)==p
        x=usp[-1];assert depth(U,x)==dl
        Bb,ib=branch(u,Bv,p);assert depth(Bb,ib)==p
        Bb=comp(align(Bb,ib,1));assert Bb[1][ib]==p and Bb[0][ib]==1
        beta=size(Bb,ucol[x]);assert beta==cnt[ucol[x]]
        STAT['m%d'%m]+=1
        return U,x,Bb,ib,m,d,dl+beta
    def colcount(u,v):    # colour counts of the branch at u towards v, node next to u has colour 1
        cnt=[0,0];todo=[(u,v,1)]
        while todo:
            x,y,c=todo.pop();col,E,sp=shape(rd(x,y))
            cnt[c]+=col.count(0);cnt[1-c]+=col.count(1)
            if y<J:
                cj=c^(len(sp)&1);cnt[cj]+=1
                for z in sk.adj[y]:
                    if z!=x:todo.append((y,z,1-cj))
        return cnt
    def Apiece(w,pa,dlast):   # first node on place pa, last on depth dlast (w's own colours)
        col,E,sp=shape(w);x=col[sp[-1]];B=col.count(x)
        col,E,sp,pl=request(w,pa,B-1-dlast);return [col,pl,E],sp[0],sp[-1]
    def align(b,i,c):return b if b[0][i]==c else flipc(b)
    def glue(blocks,edges):
        T,off=stack([b for b in blocks])
        for (i,a),(j,c) in edges:T[2]=T[2]+[(off[i]+a,off[j]+c)]
        return T,off
    def caseb_parts(u,parent):
        """blocks U,B,A,Y of case (b); returns blocks, edges among them (indices 0..3), d"""
        S=chosen[u];Bv=Bd[u];assert S!=parent and Bv!=parent and S!=Bv
        st=frozenset((u,S));cut=st in shared
        w=cuts[st][0] if cut else rd(u,S)
        U,x,Bb,ib,m,d,pa=common(u,w,Bv)
        assert nn(w)>=nn('')+colsum(u,Bv)+22
        v=S
        if cut:
            low=cuts[st][1][::-1]          # read from v outwards to the cut
            Y,iy=claim(v,low,1);assert depth(Y,iy)==1
            Y=comp(Y);assert Y[1][iy]==1;want=1;STAT['b_cut']+=1
        elif v<J:
            assert v not in arms and chosen[v]!=u
            Y,iy,dv=noR(v,u);want=dv;STAT['b_junction']+=1
        else:Y=None;STAT['b_free']+=1
        Aw=w[m:]
        if Y is None:
            # S ends at a free end: nothing beyond; last node may go on any depth d' <= 4
            want=random.randrange(5)
        A,a0,a1=Apiece(Aw,pa,want)
        A=align(A,a0,(m+1)&1);assert depth(A,a1)==want and A[1][a0]==pa
        blocks=[U,Bb,A];edges=[((0,0),(1,ib)),((0,x),(2,a0))]
        if Y is not None:
            Y=align(Y,iy,1-A[0][a1]);blocks.append(Y);edges.append(((2,a1),(3,iy)))
        return blocks,edges,d
    def colsum(u,v):return sum(colcount(u,v))
    def noR(v,parent):
        assert chosen[v]!=parent,'second half asked of a case (a) junction'
        blocks,edges,d=caseb_parts(v,parent)
        T,off=glue(blocks,edges);check(T);assert T[1][0]==d
        return T,0,d
    def claim(u,R,e):
        """R = parent stretch read from u; returns tree with far end of R on depth e, and that node's index"""
        parent=par[u];col,E,sp=shape(R);x_far=col[sp[-1]]
        assert nn(R)>=26 and mixed(R) and mixed(R[::-1])
        if u in arms:return exempt(u,R,e)
        if chosen[u]==parent:
            Bv=Bd[u];Tv=[z for z in sk.adj[u] if z not in(parent,Bv)][0]
            assert nn(R)>=colsum(u,Bv)+18
            U,x,Bb,ib,m,d,pa=common(u,R,Bv)
            A,a0,a1=Apiece(R[m:],pa,e);A=align(A,a0,(m+1)&1)
            Wt,off=glue([U,Bb,A],[((0,0),(1,ib)),((0,x),(2,a0))]);check(Wt);assert Wt[1][0]==d
            far=off[2]+a1;assert depth(Wt,far)==e
            Tp,it=branch(u,Tv,d);assert depth(Tp,it)==d
            Tp=align(Tp,it,1)
            T,off=glue([Tp,Wt],[((0,it),(1,0))]);check(T)
            far=off[1]+far;assert depth(T,far)==e;STAT['case_a']+=1
            return renum(T,off[1],far)
        blocks,edges,d=caseb_parts(u,parent)
        rcol,rE,rsp=shape(R);R0c=rcol
        # block 1: R, near end (first of R) on depth d, far end on place e
        A0=rcol.count(0);near=A0-1-d
        col,E,sp,pl=request(R,near,e);Rb=align([col,pl,E],sp[0],1);assert depth(Rb,sp[0])==d and Rb[1][sp[-1]]==e
        T,off=glue([Rb]+blocks,[((0,sp[0]),(1,0))]+[((i+1,a),(j+1,c)) for (i,a),(j,c) in edges]);check(T)
        T=comp(T);check(T);assert depth(T,sp[-1])==e;STAT['case_b']+=1
        return renum(T,off[1],sp[-1])
    def exempt(u,R,e):
        """u colour 0; G = R, X = the long arm, Y = the other; G is the lowest block, far end on place e, then turned"""
        x,y=arms[u];X=rd(u,x);Y=rd(u,y);assert nn(X)>=ARM and rich(X)
        cx,_,_=shape(X);cy,_,_=shape(Y);oX=cx.count(1);rY=cy.count(0)
        rc,_,rsp=shape(R);A0=rc.count(0)
        def G(d):
            col,E,sp,pl=request(R,A0-1-d,e);return align([col,pl,E],sp[0],1),sp[0],sp[-1]
        def arm(w,p,c=1):
            col,E,sp=shape(w);A=col.count(0);o=col[sp[-1]];B=col.count(o)
            qs=[1,2,3,0,4,B-1,B-2,B-6];random.shuffle(qs)
            for q in qs:
                if not(0<=q<B) or(o==0 and p==q):continue
                ok=lambda a,b:min(a,b)<=4 and(min(a,b)>0 or max(a,b)>=5)
                if ok(p,q) or ok(A-1-p,B-1-q):
                    col,E,sp,pl=request(w,p,q);return align([col,pl,E],sp[0],c),sp[0]
            raise RuntimeError(('no far end',w,p))
        if oX<=rY+3:
            STAT['orderII']+=1
            start=next(X[:m] for m in range(1,9) if X[:m] in SHORT);rest=X[len(start):];STAT['start%d'%len(start)]+=1
            ucol,uE,usp=shape('0'+start);U=[ucol,SHORT[start],uE];check(U);xl=usp[-1];xd=depth(U,xl)
            assert U[1][0]==4 and xd<=3
            Gb,g,far=G(4)
            Xr,b=arm(rest,xd,1-ucol[xl])
            Yb,t=arm(Y,oX-4)
            T,off=glue([Gb,U,Xr,Yb],[((0,g),(1,0)),((1,xl),(2,b)),((1,0),(3,t))])
        else:
            STAT['orderI']+=1
            d,p,dl,places=TABLE[X[:1]];assert dl==0
            ucol,uE,usp=shape('0'+X[:1]);U=[ucol,places,uE];check(U);xl=usp[-1]
            Gb,g,far=G(d)
            Yb,t=arm(Y,p)
            Ab,a=arm(X[1:],rY);Ab=flipc(Ab)     # a has u's colour
            assert Ab[0][a]==0 and Ab[1][a]==rY
            T,off=glue([Gb,U,Yb,Ab],[((0,g),(1,0)),((1,0),(2,t)),((1,xl),(3,a))])
        check(T);far=off[0]+far;assert T[1][far]==e
        T=comp(T);assert depth(T,far)==e;STAT['exempt']+=1
        return renum(T,0,far)
    def renum(T,iu,far):
        return T,far
    T,far=claim(u0,rd(u0,f),e)
    check(T);assert depth(T,far)==e
    return T,far,f
def canon(n,E,root):
    adj=[[] for _ in range(n)]
    for a,b in E:adj[a].append(b);adj[b].append(a)
    order=[root];p=[-1]*n
    for v in order:
        for y in adj[v]:
            if y!=p[v]:p[y]=v;order.append(y)
    assert len(order)==n,'not connected'
    code={};h=[0]*n
    for v in reversed(order):
        k=tuple(sorted(h[y] for y in adj[v] if y!=p[v]))
        h[v]=canon.ids.setdefault(k,len(canon.ids))
    return h[root]
canon.ids={}
def intended(sk,W,f):
    J=sk.J;E=[];n=0;jid={}
    for u in range(J):jid[u]=n;n+=1
    end={}
    for s,w in W.items():
        a,b=sorted(s);col,e,sp=shape(w);o=n;n+=len(col);E+=[(x+o,y+o) for x,y in e]
        for z,i in((a,sp[0]),(b,sp[-1])):
            if z<J:E.append((jid[z],o+i))
            else:end[z]=o+i
    return n,E,end[f]
def main():
    seed=int(sys.argv[1]);trees=int(sys.argv[2]);cap=int(sys.argv[3]) if len(sys.argv)>3 else 8000
    global COMB,ARM
    ARM=int(os.environ.get('ARM','85'))
    COMB=len(sys.argv)>4
    random.seed(seed);done=0;tried=0;lo=10**9;hi=0;Js=collections.Counter()
    while done<trees:
        tried+=1
        J=random.randrange(6,31) if COMB else random.choice([1,2,2,3,3,4,5,6,8,10,13,17,22,30])
        m=make(J,cap,-1)
        if m is None:continue
        sk,chosen,Bd,W,length,arms=m;e=random.randrange(5)
        out=build(sk,chosen,Bd,W,arms,e)
        if out is None:continue
        T,far,f=out
        n,E,r=intended(sk,W,f)
        assert n==len(T[0]),'node count'
        assert canon(n,E,r)==canon(len(T[0]),T[2],far),'wrong tree'
        col,pl,TE=T
        lab=[p if c==0 else n-1-p for c,p in zip(col,pl)]
        assert sorted(lab)==list(range(n)) and sorted(abs(lab[a]-lab[b]) for a,b in TE)==list(range(1,n))
        low=max(lab[v] for v in range(n) if col[v]==0);assert all(min(lab[a],lab[b])<=low<max(lab[a],lab[b]) for a,b in TE)
        done+=1;lo=min(lo,n);hi=max(hi,n);Js[J]+=1
    print(f'seed {seed}: {done} trees right, {lo}..{hi} nodes, junctions {dict(sorted(Js.items()))}, {dict(STAT)}')
main()
