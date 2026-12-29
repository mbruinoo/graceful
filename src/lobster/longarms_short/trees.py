# trees.py: whole trees built by the rule of LONG_ARMS_SHORT.md and tested from the definition.
# usage: python3 trees.py mode count seed    (1: Theorem 1'; 2: Theorem 2', every far place; 3: Theorem 3')
# Colours: meeting node u = 0. A labelled tree is [col, places, edges, marked node]; blocks are stacked lowest first.
import itertools, random, subprocess, sys, collections
def shape(w):
    col=[];E=[];sp=[];s=0;last=None
    for ch in w:
        v=len(col);col.append(s)
        if last is not None:E.append((last,v))
        last=v;sp.append(v)
        if ch!='0':
            m=len(col);col.append(1-s);E.append((v,m))
            for k in range(1,int(ch)):E.append((m,len(col)));col.append(s)
        s^=1
    return col,E,sp
def nn(w):return sum(int(c)+1 for c in w)
def size(w,c):return shape(w)[0].count(c)
def mixed(w):                       # as on pages one and two: letters 6 to fifth from the end
    m=w[5:len(w)-4]
    if len(m)<2 or all(c in '13' for c in m):return False
    return not any(all(c==(b if i&1 else a) for i,c in enumerate(m)) for a,b in ('02','20'))
def good(w):return '000' not in w and nn(w)>=26 and mixed(w)
TABLE={l.split()[0]:list(map(int,l.split()[3:])) for l in open('starts.txt') if l[0]!='#'}
def start(w):return next(w[:m] for m in range(1,9) if w[:m] in TABLE)
FIRST={}                            # the four one-letter rows of page one's table: letter -> (d, places)
for l in open('../longarms/utable.txt'):
    r=l.split()
    if r and len(r[0])==1:FIRST[r[0]]=(int(r[1]),list(map(int,r[4:])))
def inD(w,p,q):
    col,E,sp=shape(w);A=col.count(0);x=col[sp[-1]];B=col.count(x)
    if not(0<=p<A and 0<=q<B) or (x==0 and p==q):return False
    ok=lambda a,b:min(a,b)<=4 and (min(a,b)>0 or max(a,b)>=5)
    return ok(p,q) or ok(A-1-p,B-1-q)
srv=subprocess.Popen(['./piece'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def ask(w,p,q):
    assert good(w) and inD(w,p,q),('not a case of Statement D',w,p,q)
    srv.stdin.write(f'{w} {p} {q}\n');srv.stdin.flush();r=srv.stdout.readline().split()
    assert r!=['FAIL'],('piece not found',w,p,q)
    return list(map(int,r))
def first_on(w,x):
    """stretch w with its first spine node on place x (colour 0), far end chosen; marked: the first node"""
    col,E,sp=shape(w);N=col.count(col[sp[-1]])
    for q in [5,N-6,N-2,1,2,3,6]:
        if inD(w,x,q):
            pl=ask(w,x,q);assert pl[0]==x
            return [col,pl,E,0]
    raise RuntimeError(('no far end',w,x))
def comp(t):
    s=(t[0].count(0),t[0].count(1));return [t[0],[s[c]-1-p for c,p in zip(t[0],t[1])],t[2],t[3]]
def swap(t):return [[1-c for c in t[0]],t[1],t[2],t[3]]
def stack(blocks):
    col=[];pl=[];E=[];off=[];s=[0,0]
    for b in blocks:
        o=len(col);off.append(o);col+=b[0];pl+=[p+s[c] for c,p in zip(b[0],b[1])];E+=[(a+o,c+o) for a,c in b[2]]
        s[0]+=b[0].count(0);s[1]+=b[0].count(1)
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
C=collections.Counter()
# ---- the two block orders.  G(depth), X'(place of its first node), Y(place of its first node) return labelled blocks
#      whose marked node has colour 0 of its own block.
def order_two(G,X,o,rest,Y):
    P=start(X);col,E,sp=shape('0'+P);U=[col,TABLE[P],E,0];x=sp[-1];w=col.count(0)-1
    assert U[1][0]==4
    xd=col.count(col[x])-1-U[1][x];assert xd<=3
    g=G(4)
    t=rest(xd)                       # first node b of the rest of X on place xd
    if col[x]==0:t=swap(t)           # b has the colour opposite to x
    y=swap(Y(o-4))                   # the first node of Y has colour 1
    c,pl,Ed,off=stack([g,U,t,y])
    Ed+=[(off[0]+g[3],off[1]),(off[1]+x,off[2]+t[3]),(off[1],off[3]+y[3])]
    C['II',len(P)]+=1
    return [c,pl,Ed,off[0]+g[3]],off
def order_one(G,X,r,Y):
    col,E,sp=shape('0'+X[0]);d,plu=FIRST[X[0]];U=[col,plu,E,0];x=sp[-1]
    p=col.count(0)-1-plu[0]
    g=G(d);y=swap(Y(p));a=first_on(X[1:],r)      # a has colour 0 in the whole tree
    c,pl,Ed,off=stack([g,U,y,a])
    Ed+=[(off[0]+g[3],off[1]),(off[1],off[2]+y[3]),(off[1]+x,off[3])]
    C['I']+=1
    return [c,pl,Ed,off[0]+g[3]],off
# ---- class M:  a string (a stretch; marked node: its first letter) or (R, X, Y): R read from u outwards, root = far end
def rootword(T):return T if isinstance(T,str) else T[0][::-1]
def rn(T):
    """(nodes of the root's colour, the others)"""
    if isinstance(T,str):return size(T,0),size(T,1)
    R,X,Y=T;x=rn(X);y=rn(Y)
    c=[1+x[1]+y[1]+size(R,1),x[0]+y[0]+size(R,0)]
    k=len(R)%2
    return c[k],c[1-k]
def K(T):return 10**9 if isinstance(T,str) else size(rootword(T),0)-6
def cond(R,X,Y):
    t=rn(X)[1]-4;d=rn(Y)[0]-1-t
    return good(R) and t>=0 and d>=0 and (t<=K(Y) or d<=K(Y)) and good(rootword(X)[8:])
def label(T,q):
    """alpha-labelling of T with the root (colour 0) on place q"""
    if isinstance(T,str):return first_on(T,q)
    R,X,Y=T;assert cond(R,X,Y) and 0<=q<=K(T)
    rcol,rE,rsp=shape(R);far=rsp[-1]
    def G(depth):
        pl=ask(R,rcol.count(0)-1-depth,q);return swap([rcol,pl,rE,0])
    xw=rootword(X);P=start(xw);rest=xw[len(P):]
    X1=rest if isinstance(X,str) else (rest[::-1],X[1],X[2])
    t=rn(X)[1]-4
    def Yb(place):
        assert place==t
        if isinstance(Y,str):return first_on(Y,place)
        if t<=K(Y):C['Y by place']+=1;return label(Y,t)
        C['Y by depth']+=1;return comp(label(Y,rn(Y)[0]-1-t))
    def rst(xd):
        assert xd<=K(X1);return label(X1,xd)
    tree,off=order_two(G,xw,rn(X)[1],rst,Yb)
    col,pl,E,_=tree;root=off[0]+far
    if len(R)%2:col=[1-c for c in col]
    verify(col,pl,E);assert col[root]==0 and pl[root]==q,'root'
    return [col,pl,E,root]
# ---- random words
def word(n,style):
    w='';i=0
    while nn(w)<n:
        if style=='comb':c=random.choice('13')
        elif style=='far':c=('3' if i%2 else '0') if random.random()<.9 else random.choice('0123')
        elif style=='near':c=('0' if i%2 else '3') if random.random()<.9 else random.choice('0123')
        else:c=random.choice('0123')
        if c=='0' and w.endswith('00'):c='1'
        w+=c;i+=1
    return w
def stretch(lo,hi,after=0):
    """a mixed stretch, still mixed with 26 nodes after its first `after` letters; sometimes a comb with one other
    letter, sometimes beginning 0 0"""
    while True:
        n=random.randint(lo,hi);sty=random.choice(['any','far','near','any','one','zz'])
        if sty=='one':
            w=word(n,'comb');i=random.randrange(len(w));w=w[:i]+random.choice('02')+w[i+1:]
        elif sty=='zz':w='00'+random.choice('123')+word(n,random.choice(['any','far','near']))
        else:w=word(n,sty)
        if good(w) and (not after or good(w[after:])):return w
def build(h):
    if h==0:return stretch(26,random.choice([60,200,800]))
    for _ in range(300):
        A=build(random.randint(0,h-1));B=build(random.randint(0,h-1));R=stretch(26,random.choice([40,120,600]))
        if R[0:2]=='00' or R[-2:]=='00':continue
        for X,Y in ((A,B),(B,A)):
            if cond(R,X,Y):return (R,X,Y)
    return stretch(40,600)
def height(T):return 0 if isinstance(T,str) else 1+max(height(T[1]),height(T[2]))
if __name__=='__main__':
    mode,count,seed=map(int,sys.argv[1:4]);random.seed(seed);done=0;lo=10**9;hi=0;H=collections.Counter()
    while done<count:
        if mode==1:
            G0=stretch(26,random.choice([30,200,2000]));Y=stretch(26,random.choice([30,60,300,3000]))
            X=stretch(34,random.choice([60,100,500,4000]),after=8)
            G=lambda d,G0=G0:swap(first_on(G0,size(G0,0)-1-d))
            o=size(X,1);r=size(Y,0)
            if o<=r+3:
                rest=X[len(start(X)):]
                tree,_=order_two(G,X,o,lambda xd:first_on(rest,xd),lambda p:first_on(Y,p))
            else:tree,_=order_one(G,X,r,lambda p:first_on(Y,p))
            verify(*tree[:3]);assert len(tree[0])==1+nn(G0)+nn(X)+nn(Y)
            C['X begins 00']+=X.startswith('00');n=len(tree[0]);done+=1;lo=min(lo,n);hi=max(hi,n)
        elif mode==2:
            R=stretch(29,random.choice([32,60,100]));X=stretch(34,random.choice([60,120,600]),after=8)
            Y=stretch(26,random.choice([30,120,900]))
            if size(X,1)>size(Y,0)+3 or R[-2:]=='00':continue
            T=(R,X,Y)
            for q in range(K(T)+1):
                a=label(T,q);n=len(a[0]);assert n==sum(rn(T));done+=1;lo=min(lo,n);hi=max(hi,n)
        else:
            T=build(random.randint(1,5))
            if isinstance(T,str):continue
            q=random.choice([0,K(T),random.randint(0,K(T))]);a=label(T,q);n=len(a[0]);assert n==sum(rn(T))
            done+=1;lo=min(lo,n);hi=max(hi,n);H[height(T)]+=1
    print(f'mode {mode} seed {seed}: {done} trees right, {lo}..{hi} nodes; heights {dict(sorted(H.items()))}; {dict(sorted(C.items(),key=str))}')
