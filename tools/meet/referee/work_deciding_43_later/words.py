"""43.8 / 43.9: tables tested row by row, then the stacks of [4B] §4.3 and of the short page §§3-7 in exact node counts.
Statement D is an oracle: each request is tested for being one D allows; every joining sum is tested to be M-1, once each."""
import random,itertools,re,sys
PR='../../../../notes/proofs/'
def nodes(w): return sum(int(c)+1 for c in w)
def struct(w,u=False):
    """nodes as (colour), edges; order: [u], then per letter spine, branch, leaves. first spine colour 1 if u else 0"""
    col=[];ed=[];sp=[]
    if u: col.append(0);sp.append(0)
    for ch in w:
        c=1-col[sp[-1]] if sp else 0
        s=len(col);col.append(c)
        if sp: ed.append((sp[-1],s))
        sp.append(s)
        if ch in'123': col.append(1-c);ed.append((s,s+1))
        if ch=='2': col.append(c);ed.append((s+1,s+2))
        if ch=='3': col+=[c,c];ed+=[(s+1,s+2),(s+1,s+3)]
    return col,ed,sp
def cnt(w,c0=0):
    col,_,_=struct(w); a=col.count(0);b=len(col)-a
    return (a,b) if c0==0 else (b,a)
def row(w,pl):
    col,ed,sp=struct(w,True); n=len(col); assert len(pl)==n,(w,pl)
    for c in(0,1): assert sorted(p for p,k in zip(pl,col) if k==c)==list(range(col.count(c))),(w,pl)
    assert sorted(pl[a]+pl[b] for a,b in ed)==list(range(n-1)),(w,pl)
    x=sp[-1]; return pl[0],col.count(0)-1-pl[0],col.count(col[x])-1-pl[x]
T4={}
for l in open(PR+'long_arms_4_B_29dec.md'):
    m=re.match(r'\| ([0-3]{1,2}) \| (\d) \| (\d) \| (\d) \| (.*) \|',l)
    if m:
        pl=[int(t) for t in re.findall(r'\d+',m[5])]; assert row(m[1],pl)==(int(m[2]),int(m[3]),int(m[4])),l; T4[m[1]]=(pl,)
assert len(T4)==20 and all(row(w,T4[w][0])[2]==0 for w in '0123') and all(row(w,p[0])[0]<=4 and row(w,p[0])[1]<=4 and row(w,p[0])[2]<=2 for w,p in T4.items())
def tab(f,L,cs,dm):
    t={}
    for l in open(PR+'check_long_arms_short_B/'+f):
        z=l.split(); w=z[0];c,d,*pl=map(int,z[1:]); r=row(w,pl); assert r[0]==c and r[2]==d and c in cs and d<=dm,l
        assert c>=1+(w[0]!='0'); t[w]=(pl,)
    k=0
    for w in map(''.join,itertools.product('0123',repeat=L)):
        if '000' in w: continue
        k+=1; assert any(w[:i] in t for i in range(1,L+1)),w
    return t,k
A_,ka=tab('table_A.txt',8,{4},3); B_,kb=tab('table_B.txt',6,{1,4},5)
print('tables right: 20,',len(A_),len(B_),'rows; words with a start',ka,kb)
def allin(s): 
    return all(c in'13' for c in s) or (all(c in'02' for c in s) and all(a!=b for a,b in zip(s,s[1:])))
def is_open(w): return '000' not in w and not allin(w[3:-3])
def rich(w): return '000' not in w and not any(allin(w[i:i+8]) for i in range(len(w)-7))
class Bl: pass
def blk(w,c0,first=None,last=None):       # stretch piece; places are local ints or ('d',depth)
    b=Bl(); b.w=w;b.c=cnt(w,c0);b.ends={'first':c0,'last':(c0+len(w)-1)%2};b.p={}
    for k,v in(('first',first),('last',last)): b.p[k]=v if not isinstance(v,tuple) else b.c[b.ends[k]]-1-v[1]
    b.kind='D'; return b
def ublk(pre,pl,cu):
    col,_,sp=struct(pre,True); b=Bl();b.w='u'+pre;a=col.count(0);z=len(col)-a;b.c=(a,z) if cu==0 else (z,a)
    b.ends={'u':cu,'x':(cu+len(pre))%2};b.p={'u':pl[0],'x':pl[sp[-1]]};b.kind='U';return b
def dep(b,k): return b.c[b.ends[k]]-1-b.p[k]
def flip(S):
    o,e=S
    for b in o:
        for k in b.p: b.p[k]=dep(b,k)
    return o[::-1],e
STAT={'req':0,'trees':0}
def test(S):
    o,ed=S; pos={id(b):i for i,b in enumerate(o)}; assert len(ed)==len(o)-1
    lo=[(0,0)]
    for b in o: lo.append((lo[-1][0]+b.c[0],lo[-1][1]+b.c[1]))
    sums=[]
    for (b,k),(c,j) in ed:
        assert b.ends[k]!=c.ends[j]
        sums.append(lo[pos[id(b)]][b.ends[k]]+b.p[k]+lo[pos[id(c)]][c.ends[j]]+c.p[j])
    assert sorted(sums)==sorted(sum(x)-1 for x in lo[1:-1]),(sorted(sums),[sum(x)-1 for x in lo[1:-1]])
    for b in o:
        if b.kind=='U': continue
        assert nodes(b.w)>=26 and is_open(b.w),b.w
        p,q=b.p['first'],b.p['last'];n1=b.c[b.ends['first']];n2=b.c[b.ends['last']]
        assert 0<=p<n1 and 0<=q<n2,(p,q,n1,n2)
        same=b.ends['first']==b.ends['last']
        ok=lambda p,q:min(p,q)<=4 and (min(p,q)>0 or max(p,q)>=5) and not(same and p==q)
        assert ok(p,q) or ok(n1-1-p,n2-1-q),(p,q,n1,n2); STAT['req']+=1
    STAT['trees']+=1
def rnd(minn,good,first=''):
    pr=random.choice([[1,1,1,1],[6,1,1,1],[1,6,1,1],[1,1,6,1],[1,1,1,6],[5,0,5,1],[0,5,1,5]])
    while True:
        w=first
        while nodes(w)<minn or not good(w):
            c=random.choices('0123',pr)[0]
            t=w+c
            if '000' in t: continue
            if good is rich and not rich(t):
                if all(not rich(w+k) or '000' in w+k for k in '0123'): break
                if random.random()<.2: pr=[1,1,1,1]
                continue
            w=t
            if len(w)>minn*3+60: break
        if nodes(w)>=minn and good(w): return w
def place1(w,c0,t):     # fact 3: first node on place t
    n1,n2=cnt(w,c0)[c0],cnt(w,c0)[(c0+len(w)-1)%2]; assert 0<=t<n1,(t,n1)
    return blk(w,c0,t,n2-1 if t<=4 else 0 if n1-1-t<=4 else 1)
def meet(G,X,Y,cu,table,Yf=None,Xf=None,force2=False):
    """G(depth,colour)->(stack, end); X,Y words from u. returns stack (G lowest)"""
    P=next(X[:i] for i in range(1,9) if X[:i] in table); pl=table[P][0]; c=pl[0]
    oX=cnt(X,1-cu)[cu]; rY=cnt(Y,1-cu)[1-cu]
    if oX<=rY+c-1:
        STAT['II']=STAT.get('II',0)+1
        (g,ge),gend=G(c); U=ublk(P,pl,cu); d=dep(U,'x'); Xp=place1(X[len(P):],1-U.ends['x'],d); y=place1(Y,1-cu,oX-c)
        return g+[U,Xp,y],ge+[(gend,(U,'u')),((U,'x'),(Xp,'first')),((U,'u'),(y,'first'))]
    assert not force2
    STAT['I']=STAT.get('I',0)+1
    pl=T4[X[0]][0]; U=ublk(X[0],pl,cu); (g,ge),gend=G(U.p['u']); y=place1(Y,1-cu,dep(U,'u')); A=place1(X[1:],cu,rY)
    return g+[U,y,A],ge+[(gend,(U,'u')),((U,'u'),(y,'first')),((U,'x'),(A,'first'))]
# ---- Theorem A
def thA(N):
    for _ in range(N):
        gd=lambda w:nodes(w)>=26 and is_open(w)
        R=rnd(26,gd);Y=rnd(random.choice([26,26,40,200]),gd)
        pre=random.choice([w for w in map(''.join,itertools.product('0123',repeat=6)) if '000' not in w])
        while True:
            t=rnd(26,gd)
            if '000' not in pre+t: break
        X=pre+t; Y=random.choice([Y,X,Y])
        cu=random.randint(0,1)
        def G(c): 
            b=flip(([place1(R,1-cu,c)],[])); return b,(b[0][0],'first')
        test(meet(G,X,Y,cu,B_))
# ---- [4B] Theorem and Theorem D: rooted generator, sizes AT the limits
class Br: pass
def branch(depth,need,E_ok,needE=0):
    b=Br(); b.below=None
    if depth>0:
        kind=random.choice('abE' if E_ok else 'ab') if depth>1 else random.choice('aabEE' if E_ok else 'ab')
        if kind=='E': kids=[branch(0,0,E_ok),branch(0,0,E_ok)]; own=0
        else:
            B=branch(random.randint(0,depth-1),0,E_ok); 
            if kind=='a': T=branch(random.randint(0,depth-1),0,E_ok); own=B.n+22
            else: T=branch(random.randint(0,depth-1),B.n+22,E_ok); own=0
            kids=[B,T]
        b.below=(kind,kids)
    else: own=0;kind=None
    nd=need+(78 if need and kind=='E' else 0)          # condition 3: B + 100
    b.need=need; b.w=rnd(max(75,nd+own)+(random.choice([0,0,0,5])),rich); b.n=nodes(b.w)+(1+sum(k.n for k in b.below[1]) if b.below else 0)
    b.cut=None
    if need and kind in('a','E'):
        i=next(i for i in range(len(b.w)) if nodes(b.w[:i])>=need); b.cut=i
        assert nodes(b.w[i:])>=(75 if kind=='E' else own-3)
    return b
def child(b,c,e):       # stack with the top end of the (not chosen) branch at depth e
    if b.below is None: x=blk(b.w,c,('d',e),('d',5)); return ([x],[]),(x,'first')
    return PP(b,b.w,c,e)
def core(b,cu):
    """blocks U,B,A,(Y) for case b: returns stack and (U,'u')"""
    B,S=b.below[1]; w=S.w if S.cut is None else S.w[:S.cut]
    return ub(B,w,cu,S)
def ub(B,w,cu,S=None,e=None):
    s=cnt(w,1); be=colcount(B,1); m=1 if s[0]>=be[0+1]+7 else 2
    assert nodes(w)>=B.n+18
    U=ublk(w[:m],T4[w[:m]][0],cu); (bs,bd),bend=child(B,1-cu,dep(U,'u')); bs,bd=flip((bs,bd))
    x=U.ends['x']; beta=sum(z.c[x] for z in bs); A=w[m:]
    y=([],[]);yend=None;dA=1 if e is None else e
    lastc=(1-x+len(A)-1)%2
    if S is not None:
        if S.cut is not None: y,yend=PP(S,S.w[S.cut:],1-lastc,1); y=flip(y)
        elif S.below is not None: y,yend=QQ(S,1-lastc); dA=yend[0].p['u']; assert dA<=4
    a=blk(A,1-x,dep(U,'x')+beta,('d',dA)); assert dep(a,'first')>=5
    ed=bd+y[1]+[((U,'u'),bend),((U,'x'),(a,'first'))]+([((a,'last'),yend)] if yend else [])
    return ([U]+bs+[a]+y[0],ed),(U,'u'),a
def colcount(b,c):       # nodes of branch by colour, top end colour c
    a=list(cnt(b.w,c))
    if b.below:
        cu=(c+len(b.w))%2; a[cu]+=1
        for k in b.below[1]:
            z=colcount(k,1-cu); a[0]+=z[0];a[1]+=z[1]
    return a
def QQ(b,cu):
    assert b.below[0]=='b'; s,u,_=core(b,cu); return s,u
def PP(b,w,c,e):         # tree of w (parent stretch or its lower piece) and below, top end at depth e
    cu=(c+len(w))%2; k=b.below[0]
    if k=='a':
        B,T=b.below[1]; s,u,a=ub(B,w[::-1],cu,None,e); (ts,td),tend=child(T,1-cu,u[0].p['u'])
        return (ts+s[0],td+s[1]+[(tend,u)]),(a,'last')
    if k=='b':
        s,u,_=core(b,cu); R=blk(w[::-1],1-cu,('d',u[0].p['u']),e)
        st=flip(([R]+s[0],s[1]+[((R,'first'),u)])); return st,(R,'last')
    X,Y=(z.w for z in b.below[1]); hold=[]
    if random.random()<.5: X,Y=Y,X
    def G(d): R=blk(w[::-1],1-cu,('d',d),e); hold.append(R); return ([R],[]),(R,'first')
    st=flip(meet(G,X,Y,cu,B_)); return st,(hold[0],'last')
def thD(N,E_ok):
    mx=0
    for _ in range(N):
        t=branch(random.choice([1,1,2,2,3,4]),0,E_ok); e=random.randint(0,4)
        if t.n>300000: continue
        s,end=PP(t,t.w,0,e); test(s); assert dep(*end)==e and sum(sum(b.c) for b in s[0])==t.n; mx=max(mx,t.n)
    return mx
if __name__=='__main__':
    random.seed(int(sys.argv[1])); n=int(sys.argv[2])
    thA(n); print('Theorem A stacks',STAT); print('[4B] largest',thD(n//2,False),STAT); print('Theorem D largest',thD(n,True),STAT)
    # the 20-letter lemma, and 75 nodes -> letters, by walking all rich words' last 7 letters
    best={'':0}
    for L in range(1,20):
        nb={}
        for w,k in best.items():
            for c in '0123':
                t=w+c
                if rich(t): nb[t[-7:]]=max(nb.get(t[-7:],0),k+int(c)+1)
        best=nb
    print('most nodes in a rich word of 19 letters',max(best.values()))
