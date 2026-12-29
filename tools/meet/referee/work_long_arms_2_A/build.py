# Referee A's own builder and tester for LONG_ARMS_2.md. usage: python3 build.py [seed]
# Colours: meeting node u = 0. A tree is (col, place, edges, marked node). Blocks are stacked lowest first.
# Every whole tree is turned into ordinary labels 0..n-1 and tested: labels once each, differences 1..n-1 once each,
# every edge crosses one boundary (alpha). Pieces come from ./piece (long) or smallU.py's search (short U).
import random, subprocess, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('smallU.py').read())
SMALL=res
srv=subprocess.Popen(['./piece'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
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
def size(w,c):return shape(w)[0].count(c)
def mixed(w):
    m=w[5:len(w)-4]
    if len(m)<2 or all(c in '13' for c in m):return False
    for a,b in('02','20'):
        if all(c==(b if i&1 else a) for i,c in enumerate(m)):return False
    return True
def D(w,p,q):
    col,E,sp=shape(w);A=col.count(0);x=col[sp[-1]];B=col.count(x)
    if not(0<=p<A and 0<=q<B) or(x==0 and p==q):return False
    ok=lambda a,b:min(a,b)<=4 and(min(a,b)>0 or max(a,b)>=5)
    return ok(p,q) or ok(A-1-p,B-1-q)
def ask(w,p,q):
    assert '000' not in w and mixed(w) and nn(w)>=26 and D(w,p,q),('not a case of Statement D',w,p,q)
    srv.stdin.write(f'{w} {p} {q}\n');srv.stdin.flush();r=srv.stdout.readline().split()
    if r==['FAIL']:return None
    return list(map(int,r))
def end_fixed(w,end,x):
    """stretch with first (end=0) or last (end=1) spine node on place x, other end chosen"""
    col,E,sp=shape(w);o=col[sp[0 if end else -1]];N=col.count(o)
    for y in [N-6,N-2,N-3,N-4,N-7,2,1,3,5,6]:
        p,q=(y,x) if end else (x,y)
        if D(w,p,q):
            pl=ask(w,p,q)
            if pl is not None:
                assert pl[sp[-1 if end else 0]]==x
                return [col,pl,E,sp]
    raise RuntimeError(('no piece',w,end,x))
def cnt(t,c):return t[0].count(c)
def comp(t):
    s=(cnt(t,0),cnt(t,1));return [t[0],[s[c]-1-p for c,p in zip(t[0],t[1])],t[2],t[3]]
def flipc(t):return [[1-c for c in t[0]],t[1],t[2],t[3]]
def stack(blocks):
    col=[];pl=[];E=[];off=[];s=[0,0]
    for b in blocks:
        o=len(col);off.append(o);col+=b[0];pl+=[p+s[c] for c,p in zip(b[0],b[1])];E+=[(a+o,c+o) for a,c in b[2]]
        s[0]+=cnt(b,0);s[1]+=cnt(b,1)
    return col,pl,E,off
def verify(col,pl,E):
    n=len(col);assert len(E)==n-1
    lab=[p if c==0 else n-1-p for c,p in zip(col,pl)]
    assert sorted(lab)==list(range(n)),'labels'
    assert sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,n)),'differences'
    low=max(lab[v] for v in range(n) if col[v]==0)
    assert all(min(lab[a],lab[b])<=low<max(lab[a],lab[b]) for a,b in E),'alpha'
    par=list(range(n))
    def f(i):
        while par[i]!=i:par[i]=par[par[i]];i=par[i]
        return i
    for a,b in E:
        assert f(a)!=f(b);par[f(a)]=f(b)
# ---- trees seen from a marked node g: function depth -> [col, pl, E, g], g of colour 1 (neighbour of u)
def stretchG(w):            # g = the first spine node of w
    def G(d):
        col=shape(w)[0];N=col.count(0);t=end_fixed(w,0,N-1-d);t=flipc([t[0],t[1],t[2],0]);return t
    return G
def Ublock(word):           # u + word, u colour 0 = node 0
    return shape('0'+word)
def meet(G,X,Y,rule,cutk=None):
    """G: function(depth). X, Y arm words read from u. rule 'page' = the page's long start; 'short' = referee's short start.
    returns (col,pl,E,iG,iu, order)"""
    r=size(Y,0);o=size(X,1)         # colours of the arm's own shape: first spine node is its colour 0
    # in the whole tree the first node of an arm has colour 1: r(Z)=colour 0 of shape, o(Z)=colour 1
    r=size(Y,0);o=size(X,1)
    w1=int(X[0]!='0')
    if rule=='page':
        k=next(k for k in range(12,len(X),2) if nn(X[:k])>=25 and mixed('0'+X[:k]) and '000' not in '0'+X[:k]
               and mixed(X[k:]) and nn(X[k:])>=32)
        limit=r+3
    else:
        k=next(m for m in range(1,9) if X[:m] in SMALL);c=SMALL[X[:k]][0];limit=r+c-1
    cross=limit if rule=='page' else r+w1
    if o<=cross:
        ucol,uE,usp=Ublock(X[:k]);w=ucol.count(0)-1
        if rule=='page':
            c=4;upl=ask('0'+X[:k],c,ucol.count(ucol[usp[-1]])-2)
        else:
            upl=SMALL[X[:k]][2]
        xl=usp[-1];xd=ucol.count(ucol[xl])-1-upl[xl]
        U=[ucol,upl,uE]
        rest=X[k:];col,E,sp=shape(rest)
        t=end_fixed(rest,0,xd)
        # rest's first node has the colour opposite to x in the whole tree
        if 1-ucol[xl]==1:t=flipc(t)
        Yt=flipc(end_fixed(Y,0,o-c))
        g=G(c)
        col,pl,E,off=stack([g,U,t,Yt])
        E+=[(off[0]+g[3],off[1]),(off[1]+xl,off[2]),(off[1],off[3])]
        return col,pl,E,off[0]+g[3],off[1],'II'
    ucol,uE,usp=Ublock(X[:1])
    d=None
    for dd in (0,1):
        pp=ucol.count(0)-1-dd
        if pp not in(0,1):continue
        upl=find(ucol,uE,dd)
        if upl is not None and upl[usp[-1]]==ucol.count(1)-1:d,p=dd,pp;break
    assert d is not None
    U=[ucol,upl,uE]
    Yt=flipc(end_fixed(Y,0,p))
    A=X[1:];At=end_fixed(A,0,r)    # a: second spine node, colour 0 in the whole tree
    g=G(d)
    col,pl,E,off=stack([g,U,Yt,At])
    E+=[(off[0]+g[3],off[1]),(off[1],off[2]),(off[1]+usp[-1],off[3])]
    return col,pl,E,off[0]+g[3],off[1],'I'
# ---- random words
def word(n,style):
    w='';i=0
    while nn(w)<n:
        if style=='comb':c=random.choice('13')
        elif style=='far':c=('3' if i%2 else '0') if random.random()<.9 else random.choice('0123')   # heavy on other colour
        elif style=='near':c=('0' if i%2 else '3') if random.random()<.9 else random.choice('0123')
        elif style=='alt':c='0' if i%2 else '2'
        else:c=random.choice('0123')
        if c=='0' and w.endswith('00'):c='1'
        w+=c;i+=1
    return w
def pagelong(X):
    return any(nn(X[:k])>=25 and mixed('0'+X[:k]) and '000' not in '0'+X[:k] and mixed(X[k:]) and nn(X[k:])>=32 for k in range(12,len(X),2))
def arm_page(n,style):
    for _ in range(2000):
        w=word(n,style)
        if pagelong(w) and mixed(w[1:]):return w
    raise RuntimeError('no arm')
