# Theorem 3 with the referee's builder: trees of class M, long chains of meetings, the condition pushed to its edges.
exec(open('build.py').read())
import collections
seed=int(sys.argv[1]);count=int(sys.argv[2]);random.seed(seed)
# a tree of class M: a string (stretch, root = its first letter) or (R, X, Y): R read from u outwards, root = its far end
def rootword(T):return T if isinstance(T,str) else T[0][::-1]           # top stretch read from the root
def rn(T):
    """(nodes of the root's colour, others)"""
    if isinstance(T,str):return size(T,0),size(T,1)
    R,X,Y=T;x=rn(X);y=rn(Y)
    c=[1+x[1]+y[1],x[0]+y[0]]         # colour of u, colour of the arms' first nodes
    c[1]+=size(R,0);c[0]+=size(R,1)
    k=len(R)%2                        # colour of the root: letter k of R has colour k mod 2
    return c[k],c[1-k]
def K(T):return 10**9 if isinstance(T,str) else size(rootword(T),0)-6
def cuts(w):
    for k in range(12,len(w),2):
        if nn(w[:k])>=25 and mixed('0'+w[:k]) and '000' not in '0'+w[:k] and mixed(w[k:]) and nn(w[k:])>=32:return k
def cond(R,X,Y):
    t=rn(X)[1]-4;d=rn(Y)[0]-1-t
    return t>=0 and d>=0 and (t<=K(Y) or d<=K(Y)) and cuts(rootword(X)) is not None
C=collections.Counter()
def label(T,q):
    """alpha-labelling of T with the root (colour 0) on place q: [col,pl,E,root]"""
    if isinstance(T,str):
        a=end_fixed(T,0,q);return [a[0],a[1],a[2],0]
    R,X,Y=T;assert cond(R,X,Y) and 0<=q<=K(T)
    rcol,rE,rsp=shape(R);far=rsp[-1]
    pl=ask(R,rcol.count(0)-1-4,q);assert pl is not None;g=flipc([rcol,pl,rE,far])
    xw=rootword(X);k=cuts(xw);rest=xw[k:]
    ucol,uE,usp=Ublock(xw[:k]);xl=usp[-1]
    upl=ask('0'+xw[:k],4,ucol.count(ucol[xl])-2);U=[ucol,upl,uE]
    X1=rest if isinstance(X,str) else (rest[::-1],X[1],X[2])
    xt=flipc(label(X1,1)+[]) if False else None
    a=label(X1,1);xr=a[3];Xb=[[1-c for c in a[0]],a[1],a[2],xr]
    t=rn(X)[1]-4;d=rn(Y)[0]-1-t
    if isinstance(Y,str):b=label(Y,t);C['Y stretch']+=1
    elif t<=K(Y):b=label(Y,t);C['Y by place']+=1;C['t = K_Y']+=t==K(Y)
    else:
        b=label(Y,d);b=comp(b)+[] if False else [b[0],comp(b)[1],b[2],b[3]];C['Y by depth']+=1;C['d = K_Y']+=d==K(Y)
    Yb=[[1-c for c in b[0]],b[1],b[2],b[3]]
    col,pl,E,off=stack([g,U,Xb,Yb])
    E+=[(off[0],off[1]),(off[1]+xl,off[2]+Xb[3]),(off[1],off[3]+Yb[3])]
    if len(R)%2: col=[1-c for c in col]            # root colour becomes 0
    verify(col,pl,E);assert col[off[0]+far]==0 and pl[off[0]+far]==q,'root'
    return [col,pl,E,off[0]+far]
def stretch(lo,hi):
    while True:
        w=word(random.randint(lo,hi),random.choice(['any','any','far','near']))
        if mixed(w) and nn(w)>=32:return w
def arm():
    while True:
        w=stretch(80,random.choice([120,300,900]))
        if cuts(w) and cuts(w[::-1]):return w
def build(h):
    if h==0:return random.choice([arm,arm,lambda:stretch(32,600)])()
    for _ in range(400):
        A=build(random.randint(0,h-1));B=build(random.randint(0,h-1));R=stretch(32,random.choice([50,150,700,2000]))
        if random.random()<.5 and rootword(A)!=None:pass
        for X,Y in ((A,B),(B,A)):
            if cond(R,X,Y):
                if cuts(R[::-1]):return (R,X,Y)
    return arm()
done=0;mx=0;hmax=collections.Counter()
def height(T):return 0 if isinstance(T,str) else 1+max(height(T[1]),height(T[2]))
while done<count:
    T=build(random.randint(1,6))
    if isinstance(T,str):continue
    q=random.choice([0,K(T),random.randint(0,K(T))])
    a=label(T,q);assert len(a[0])==sum(rn(T));done+=1;mx=max(mx,len(a[0]));hmax[height(T)]+=1
print(f'seed {seed}: {done} trees of class M right, up to {mx} nodes; heights {dict(sorted(hmax.items()))}; joins {dict(C)}')
